"""Native-duration inference and a common VRM comparison recorder, served only on localhost."""
from __future__ import annotations
import json
import secrets
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs, quote
import numpy as np
from ..io import sha256_file
from ..device import resolve_device
from ..avatar.export import build_motion, write_motion, skeleton_video, EXPRESSIONS
from .common import MOTION_MODELS, digest, norm, read_json, save_json, utc
from .dataset import Data
from .features import save_npz
from .training import load_run, predict_text, predict_motion
from .evaluation import choose_runs
from .reference import retrieve

def local_folder(ctx, value):
    p = Path(value).resolve()
    if not p.is_relative_to(ctx.out) or p == ctx.out:
        raise ValueError("Render folder must be inside the selected full-study output root")
    return p

def infer(ctx):
    data = Data(ctx)
    query = ctx.args.query
    if not norm(query):
        raise ValueError("Enter a nonempty Bangla sentence")
    seed = ctx.args.seed
    runs = choose_runs(ctx, require_all=False)
    key = f"model_a:{seed}"
    if key not in runs:
        raise ValueError("A completed full-study Model A checkpoint is required")
    device, _ = resolve_device(ctx.args.device)
    front, meta = load_run(ctx, ctx.source(runs[key]["path"]), data, device)
    result = predict_text(front, data, {"bangla_norm": norm(query)}, device)
    gloss = " ".join(result["tokens"])
    if not gloss.strip():
        raise ValueError("Model A emitted an empty gloss; no target-gloss replacement was made")
    tag = utc().replace(":", "").replace("-", "") + "_" + secrets.token_hex(3)
    folder = ctx.path(f"render/query_{tag}")
    folder.mkdir(parents=True, exist_ok=False)
    outputs = []
    for name in MOTION_MODELS:
        key = f"{name}:{seed}"
        if key not in runs:
            raise ValueError(f"Missing completed checkpoint: {key}")
        model, motion_meta = load_run(ctx, ctx.source(runs[key]["path"]), data, device)
        p = predict_motion(model, data, {"gloss_norm": gloss}, device, gloss=gloss)
        path = folder / f"points_{name}.npz"
        save_npz(path, x=p["x"])
        outputs.append({"name": name, "points": path.name, "points_sha256": sha256_file(path),
                        "frames": len(p["x"]), "guard_hit": p["guard_hit"],
                        "run_id": motion_meta["run_id"], "checkpoint_sha256": runs[key]["checkpoint_sha256"]})
    info = {"status": "INFERRED_NOT_RENDERED", "query": query, "predicted_gloss": gloss,
            "seed": seed, "model_a": result, "model_a_run": meta["run_id"], "models": outputs,
            "synthetic_training": True, "meaning_validation": "NOT_PERFORMED", "at": utc(),
            "fingerprints": ctx.fingerprints()}
    save_json(folder / "INFERENCE.json", info)
    return render_folder(ctx, folder)

def render_folder(ctx, folder=None):
    folder = local_folder(ctx, folder or ctx.args.folder)
    info = read_json(folder / "INFERENCE.json")
    data = Data(ctx)
    first = data.feature(data.rows("train")[0]["sha256"])
    names = [str(n) for n in first["blend_names"].tolist()]
    valid_names = all(n in names for values in EXPRESSIONS.values() for n in values)
    if not valid_names:
        raise ValueError("Training feature blendshape taxonomy cannot be mapped to the existing VRM exporter")
    settings = ctx.config["render"]
    if settings["width"] != 480 or settings["height"] != 540:
        raise ValueError("This common viewer currently uses fixed 480x540 model panels")
    panels, diagnostics = [], {}
    for row in info["models"]:
        path = folder / row["points"]
        if sha256_file(path) != row["points_sha256"]:
            raise ValueError("Native prediction points changed")
        with np.load(path, allow_pickle=False) as z:
            x = z["x"]
        if x.shape != (len(x), 208) or not np.isfinite(x).all() or len(x) < 2:
            raise ValueError("Invalid full-study predicted point array")
        mask = np.ones((len(x), 4), dtype=bool)
        motion, report = build_motion(x, mask, ctx.config["fps"], names, row["name"],
                                     {"query": info["query"], "run_id": row["run_id"],
                                      "synthetic_training": True, "meaning_review": "NOT_PERFORMED"}, settings["smooth"])
        name = f"motion_{row['name']}.json"
        write_motion(folder / name, motion)
        row["motion"] = name
        diagnostics[row["name"]] = report
        panels.append({"raw": x, "mask": mask, "title": row["name"], "subtitle": "Predicted gloss input"})
    reference = retrieve(ctx, info["query"])
    if reference["index"] is not None:
        reference["video_url"] = f"/dataset/initial_dataset/SIGN_LANGUAGE_DATA/{reference['index']}.mp4"
    debug = {"status": "NOT_RUN"}
    try:
        count = skeleton_video(folder / "skeleton_debug.webm", panels, ctx.config["fps"],
                               float(first["shoulder_width_m"]), "Derived skeleton debug; meaning not human-reviewed", codec="VP80")
        debug = {"status": "ENCODED_PLAYBACK_UNVERIFIED", "frames": count,
                 "sha256": sha256_file(folder / "skeleton_debug.webm")}
    except RuntimeError as e:
        debug = {"status": "CODEC_UNAVAILABLE", "error": str(e)}
    manifest = {**info, "status": "PREPARED_PLAYBACK_UNVERIFIED", "reference": reference,
                "render": settings, "roundtrip_canonical": diagnostics, "skeleton": debug,
                "same_avatar_camera_lighting": True, "native_duration": True,
                "ended_policy": "Hold final pose with an ENDED label; never stretch to reference length",
                "save_token": secrets.token_urlsafe(32)}
    save_json(folder / "RENDER_CONFIG.json", manifest)
    if not folder.is_relative_to(ctx.root):
        manifest["viewer_url"] = None
    else:
        rel = folder.relative_to(ctx.root).as_posix()
        manifest["viewer_url"] = f"http://127.0.0.1:{getattr(ctx.args, 'port', 8766)}/web/avatar_viewer/comparison.html?comparison=/{quote(rel)}/"
    save_json(folder / "RENDER_CONFIG.json", manifest)
    ctx.record("P13_prepare", "PREPARED_PLAYBACK_UNVERIFIED", folder=str(folder), skeleton=debug)
    return manifest

def compose(ctx):
    folder = local_folder(ctx, ctx.args.folder)
    report = folder / "RENDER_COMPLETE.json"
    if not report.exists():
        return {"status": "AWAITING_BROWSER_RECORDING", "viewer_url": read_json(folder / "RENDER_CONFIG.json")["viewer_url"],
                "action": "Start the local serve command; open the viewer and record one pass"}
    result = read_json(report)
    if sha256_file(folder / "comparison.webm") != result["sha256"]:
        raise ValueError("Recorded comparison video changed")
    return result

def serve(ctx):
    class Handler(SimpleHTTPRequestHandler):
        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()
        def do_POST(self):
            parsed = urlparse(self.path)
            if parsed.path != "/api/full-v1/save":
                self.send_error(404); return
            try:
                origin = self.headers.get("Origin", "")
                if origin not in (f"http://127.0.0.1:{ctx.args.port}", f"http://localhost:{ctx.args.port}"):
                    raise ValueError("Only this localhost viewer may save a recording")
                name = parse_qs(parsed.query).get("folder", [""])[0]
                folder = local_folder(ctx, ctx.root / name.lstrip("/"))
                manifest = read_json(folder / "RENDER_CONFIG.json")
                if not secrets.compare_digest(self.headers.get("X-Render-Token", ""), manifest["save_token"]):
                    raise ValueError("Invalid render token")
                size = int(self.headers.get("Content-Length", "0"))
                if size < 4 or size > 2_000_000_000:
                    raise ValueError("Invalid recording size")
                content = self.rfile.read(size)
                if len(content) != size or content[:4] != b"\x1a\x45\xdf\xa3":
                    raise ValueError("Recording is not a complete WebM container")
                target = folder / "comparison.webm"
                with target.open("xb") as f:
                    f.write(content)
                result = {"status": "BROWSER_RECORDED", "bytes": size, "sha256": sha256_file(target), "at": utc(),
                          "meaning_review": "NOT_PERFORMED", "playback_review": "NOT_PERFORMED"}
                save_json(folder / "RENDER_COMPLETE.json", result)
                ctx.record("P13_record", "BROWSER_RECORDED", **result)
                self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(result).encode())
            except (OSError, ValueError, KeyError) as e:
                self.send_error(400, str(e))
    print(f"Local viewer server: http://127.0.0.1:{ctx.args.port}/; Ctrl+C stops it", flush=True)
    with ThreadingHTTPServer(("127.0.0.1", ctx.args.port), partial(Handler, directory=str(ctx.root))) as server:
        try: server.serve_forever()
        except KeyboardInterrupt: pass
