"""Local web server for the avatar app (Python standard library only; localhost by default).

Routes
  GET  /                      the app page
  GET  /app/*, /avatar/*, /vendor/*   app files (web/)
  GET  /assets/avatar.vrm     the VRM avatar
  GET  /api/status            what is loaded (data, models, device)
  GET  /api/examples          validation sentences for quick testing
  GET  /api/demo              the procedural demo motion (labelled DEMO)
  POST /api/generate          {"text": "..."} -> gloss + motion per model + exact dataset reference
  POST /api/reload            reload checkpoints (after training finished)
  GET  /api/results           training runs, validation results, final test results (after the final test only)
  GET  /media/video/<i>.mp4   an allowed dataset reference video (supports seeking)
  GET  /media/figure/<split>/<name>.png   a result figure (validation; test only after the final test)
"""
from __future__ import annotations

import json
import mimetypes
import re
import threading
import traceback
import webbrowser
from functools import partial
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

from .common import root as lab_root
from .demo import demo_motion
from .inference import Engine, InputError

CDN_IMPORTMAP = {"imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.186.1/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.1/examples/jsm/",
    "@pixiv/three-vrm": "https://cdn.jsdelivr.net/npm/@pixiv/three-vrm@3.5.5/lib/three-vrm.module.min.js"}}
LOCAL_IMPORTMAP = {"imports": {"three": "/vendor/three.module.js", "three/addons/": "/vendor/jsm/",
                               "@pixiv/three-vrm": "/vendor/three-vrm.module.min.js"}}
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
         ".json": "application/json", ".vrm": "application/octet-stream", ".mp4": "video/mp4"}
MAX_BODY = 64 * 1024


class App:
    def __init__(self, lab_config=None, work_dir=None, device=None, port=None, host=None):
        self.root = lab_root()
        self.engine = Engine(lab_config=lab_config, work_dir=work_dir, device=device)
        app = self.engine.ctx.settings["app"]
        self.host = host or app["host"]
        self.port = int(port or app["port"])
        self.web = self.root / "web"
        self.vrm = self.root / "assets/avatar/Base_Female.vrm"
        self._demo = None
        self._demo_lock = threading.Lock()

    def demo(self):
        with self._demo_lock:
            if self._demo is None:
                ctx = self.engine.ctx
                self._demo = demo_motion(ctx.config["fps"], ctx.config["render"]["smooth"])
            return self._demo

    def importmap(self):
        local = (self.web / "vendor/three.module.js").is_file() and (self.web / "vendor/three-vrm.module.min.js").is_file()
        return json.dumps(LOCAL_IMPORTMAP if local else CDN_IMPORTMAP)

    def allowed_hosts(self):
        names = {self.host, "127.0.0.1", "localhost"}
        return {f"{n}:{self.port}" for n in names}


class Handler(BaseHTTPRequestHandler):
    server_version = "BdSLLab/1.0"

    def __init__(self, *args, app: App, **kwargs):
        self.app = app
        super().__init__(*args, **kwargs)

    def log_message(self, fmt, *args):  # quieter console: one line per request
        print(f"[app] {self.address_string()} {fmt % args}", flush=True)

    # ------------------------------------------------------------ helpers
    def _host_ok(self):
        # Blocks DNS-rebinding: only requests addressed to this local server are answered.
        return self.headers.get("Host", "") in self.app.allowed_hosts()

    def _json(self, status, value):
        body = json.dumps(value, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _file(self, path: Path, base: Path, content=None):
        try:
            path = path.resolve()
            if not path.is_relative_to(base.resolve()) or not path.is_file():
                return self._json(404, {"error": "Not found"})
        except OSError:
            return self._json(404, {"error": "Not found"})
        ctype = TYPES.get(path.suffix.lower()) or mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        size = path.stat().st_size
        start, end = 0, size - 1
        rng = self.headers.get("Range")
        if content is None and rng:
            m = re.fullmatch(r"bytes=(\d*)-(\d*)", rng.strip())
            if not m or (not m.group(1) and not m.group(2)):
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return
            if m.group(1):
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            else:
                start = max(0, size - int(m.group(2)))
            end = min(end, size - 1)
            if start > end:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        if content is not None:
            data = content.encode("utf-8")
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)
            return
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "no-store" if path.suffix in (".html", ".js", ".css") else "max-age=3600")
        self.end_headers()
        with path.open("rb") as f:
            f.seek(start)
            left = end - start + 1
            while left > 0:
                chunk = f.read(min(1 << 20, left))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    return
                left -= len(chunk)

    # ------------------------------------------------------------ GET
    def do_GET(self):
        if not self._host_ok():
            return self._json(403, {"error": "Unexpected Host header"})
        path = urlparse(self.path).path
        app, web = self.app, self.app.web
        try:
            if path in ("/", "/index.html"):
                html = (web / "app/index.html").read_text(encoding="utf-8")
                html = html.replace("<!--IMPORTMAP-->", f'<script type="importmap">{app.importmap()}</script>')
                return self._file(web / "app/index.html", web, content=html)
            for prefix in ("/app/", "/avatar/", "/vendor/"):
                if path.startswith(prefix):
                    return self._file(web / path.lstrip("/"), web)
            if path == "/assets/avatar.vrm":
                return self._file(app.vrm, app.root / "assets")
            if path == "/api/status":
                return self._json(200, app.engine.status())
            if path == "/api/examples":
                return self._json(200, {"examples": app.engine.examples()})
            if path == "/api/demo":
                return self._json(200, app.demo())
            if path == "/api/results":
                from .results import collect
                return self._json(200, collect(app.engine.ctx))
            m = re.fullmatch(r"/media/figure/(val|test)/([^/]+)", path)
            if m:
                from .results import figure_path
                # The browser sends "+" as %2B; the decoded name may hold no "/" (figure_path checks it).
                figure = figure_path(app.engine.ctx.out, m.group(1), unquote(m.group(2)))
                if figure is None:
                    return self._json(404, {"error": "This figure is not available"})
                return self._file(figure, figure.parent)
            m = re.fullmatch(r"/media/video/(\d+)\.mp4", path)
            if m:
                video = app.engine.allowed_video(m.group(1))
                if video is None:
                    return self._json(404, {"error": "This video is not available as a reference"})
                return self._file(video, video.parent)
            if path == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
                return
            return self._json(404, {"error": "Not found"})
        except (BrokenPipeError, ConnectionResetError):
            return
        except Exception as exc:
            traceback.print_exc()
            return self._json(500, {"error": f"{type(exc).__name__}: {exc}"})

    # ------------------------------------------------------------ POST
    def do_POST(self):
        if not self._host_ok():
            return self._json(403, {"error": "Unexpected Host header"})
        origin = self.headers.get("Origin")
        if origin and origin.split("://", 1)[-1] not in self.app.allowed_hosts():
            return self._json(403, {"error": "Requests from other web pages are not accepted"})
        path = urlparse(self.path).path
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > MAX_BODY:
                return self._json(413, {"error": "Request too large"})
            body = json.loads(self.rfile.read(size).decode("utf-8") or "{}") if size else {}
            if path == "/api/generate":
                if self.headers.get("Content-Type", "").split(";")[0].strip() != "application/json":
                    return self._json(415, {"error": "Send JSON"})
                return self._json(200, self.app.engine.generate(body.get("text", "")))
            if path == "/api/reload":
                with self.app.engine.lock:
                    self.app.engine.load()
                return self._json(200, self.app.engine.status())
            return self._json(404, {"error": "Not found"})
        except InputError as exc:
            return self._json(400, {"error": str(exc)})
        except (ValueError, UnicodeDecodeError) as exc:
            return self._json(400, {"error": f"Could not process the input: {exc}"})
        except Exception as exc:
            traceback.print_exc()
            return self._json(500, {"error": f"Internal error: {type(exc).__name__}: {exc}"})


def has_display() -> bool:
    """True when a desktop session (X11 or Wayland) is available; always True outside Linux."""
    import os
    import sys
    if not sys.platform.startswith("linux"):
        return True
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def make_server(app: App) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((app.host, app.port), partial(Handler, app=app))
    server.daemon_threads = True
    return server


def serve(lab_config=None, work_dir=None, device=None, port=None, host=None, open_browser=None):
    app = App(lab_config=lab_config, work_dir=work_dir, device=device, port=port, host=host)
    status = app.engine.status()
    print(f"Workspace: {status['workspace']} ({status['workspace_kind']})")
    print(f"Device: {status['device']} ({status['device_note']})")
    for name, m in status["models"].items():
        print(f"  {m['label']:<44} {'loaded ' + m['run_id'] if m['loaded'] else 'NOT loaded: ' + m['reason']}")
    for p in status["problems"]:
        print(f"  NOTE: {p}")
    server = make_server(app)
    url = f"http://{'127.0.0.1' if app.host in ('127.0.0.1', '0.0.0.0') else app.host}:{app.port}/"
    print(f"\nOpen {url} in a browser. Press Ctrl+C here to stop the app.\n", flush=True)
    want = open_browser if open_browser is not None else app.engine.ctx.settings["app"]["open_browser"]
    if want and not has_display():
        # Without a desktop (e.g. an SSH login) Python could start a text-mode browser in this terminal.
        print("No desktop display was found (for example an SSH login), so no browser is opened here.\n"
              f"To see the app on your own computer: ssh -L {app.port}:127.0.0.1:{app.port} <user>@<lab-pc-address>,\n"
              f"keep that window open, and open {url} in your own browser.\n", flush=True)
        want = False
    if want:
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()
