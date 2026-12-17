"""./verify.sh: automated checks, from quick (environment + tests) to end-to-end (real models).

  --env     environment only (no tests)
  (none)    environment + the automated test suite
  --e2e     end-to-end on the current workspace: starts the app server in the background on a
            free port, checks status, demo, the study results view, generation for validation
            sentences (all three motion families + reference), video streaming, then stops. Needs a prepared dataset and
            trained models. Saves reports/E2E_CHECK.json.
The browser rendering itself is checked by you: docs/MANUAL_SETUP_GUIDE.md, Appendix E.
"""
from __future__ import annotations

import json
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

import numpy as np

from bdsl.full.common import save_json

from .common import root as lab_root, say


def run_tests(extra=()):
    cmd = [sys.executable, "-m", "pytest", "-q", *extra]
    say("Running: " + " ".join(cmd))
    return subprocess.run(cmd, cwd=lab_root()).returncode


def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _get(url, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **(headers or {})},
                                 method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.status, r.read(), dict(r.headers)


def end_to_end(lab_config=None, work_dir=None, sentences=3):
    from .server import App, make_server
    report = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "checks": []}

    def check(name, ok, detail=""):
        report["checks"].append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
        say(f"  [{'PASS' if ok else 'FAIL'}] {name} {detail}")
        return ok

    port = _free_port()
    app = App(lab_config=lab_config, work_dir=work_dir, port=port, host="127.0.0.1")
    server = make_server(app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{port}"
    try:
        _, body, _ = _get(base + "/api/status")
        status = json.loads(body)
        report["status"] = status
        check("Server answers /api/status", True, f"workspace kind {status['workspace_kind']}, device {status['device']}")
        check("Dataset prepared", status["data_ready"])
        loaded = [n for n, m in status["models"].items() if m["loaded"]]
        check("All four models loaded (Model A + 3 motion families)", len(loaded) == 4, f"loaded: {loaded}")
        code, page, _ = _get(base + "/")
        check("App page served with import map", code == 200 and b'type="importmap"' in page)
        _, body, _ = _get(base + "/api/demo")
        demo = json.loads(body)
        check("Demo motion is labelled and valid", demo["kind"] == "demo" and demo["motion"]["n_frames"] > 10)
        _, body, _ = _get(base + "/api/results")
        res = json.loads(body)
        done = sum(r["status"] == "completed" for r in res["training"])
        check("Study results view answers", "validation" in res and "final_test" in res,
              f"validation report {'shown' if res['validation']['available'] else 'not written yet'}, "
              f"{done} of {len(res['training'])} training runs completed")
        _, body, _ = _get(base + "/api/examples")
        examples = json.loads(body)["examples"][:sentences]
        subset = status["workspace_kind"] == "engineering_subset"
        note = f"{len(examples)} used"
        if not examples and subset and app.engine.data is not None:
            # A tiny engineering subset may have no validation sentence made only of known words.
            examples = [{"text": r["bangla"]} for r in app.engine.data.rows("train", text=True)[:sentences]]
            note = f"none in this engineering subset; {len(examples)} TRAINING sentences used instead"
        check("Example sentences available", bool(examples) and (bool(json.loads(body)["examples"]) or subset), note)
        for ex in examples:
            t0 = time.perf_counter()
            _, body, _ = _get(base + "/api/generate", {"text": ex["text"]}, {"Origin": base})
            r = json.loads(body)
            models = [m for m in r["models"] if m.get("available")]
            finite = all(np.isfinite(np.asarray(m["motion"]["local_quat_canonical_rest"]["head"], dtype=float)).all() for m in models)
            check(f"Generate '{ex['text'][:40]}'", r["status"] == "ok" and len(models) == 3 and finite,
                  f"gloss '{r['gloss']['text'] if r['gloss'] else None}', frames {[m['frames'] for m in models]}, "
                  f"{time.perf_counter() - t0:.1f} s")
            ref = r["reference"]
            check("  exact dataset reference found", ref["status"] == "exact", f"index {ref.get('index')}")
            if ref.get("video_url"):
                code, chunk, headers = _get(base + ref["video_url"], headers={"Range": "bytes=0-1023"})
                check("  reference video streams with seeking", code == 206 and len(chunk) == 1024,
                      headers.get("Content-Range", ""))
        code = None
        try:
            _get(base + "/api/generate", {"text": "hello"}, {"Origin": base})
        except urllib.error.HTTPError as e:
            code = e.code
        check("Non-Bangla input gets a clear error (400)", code == 400)
        try:
            _get(base + "/api/generate", {"text": "আমি"}, {"Origin": "http://evil.example"})
            code = 200
        except urllib.error.HTTPError as e:
            code = e.code
        check("Requests from other web pages are refused (403)", code == 403)
    finally:
        server.shutdown()
        server.server_close()
    report["status_overall"] = "PASS" if all(c["status"] == "PASS" for c in report["checks"]) else "FAIL"
    out = app.engine.ctx.path("reports/E2E_CHECK.json")
    save_json(out, {k: v for k, v in report.items() if k != "status"})
    say(f"\nEnd-to-end: {report['status_overall']} (saved to {out})")
    say("Next: check the browser yourself (docs/MANUAL_SETUP_GUIDE.md, Appendix E).")
    return report
