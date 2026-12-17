"""P04/P05: full-video derived targets, QC, split freeze and train-only preprocessing."""
from __future__ import annotations
import io
import json
import time
from collections import defaultdict
from pathlib import Path
import numpy as np
from ..io import atomic_write_bytes, sha256_file, sha256_text_canonical
from ..features.normalize import N_FEAT, PARTS, clip_motion, expand_mask, Standardizer
from .common import digest, read_csv, read_json, save_json, write_csv, yes, utc

KEYS = {"x", "mask", "observed", "interp", "t_ms", "src_t_ms", "src_frame", "shoulder_width_m", "blend_names", "meta"}

def save_npz(path, **arrays):
    buffer = io.BytesIO()
    np.savez_compressed(buffer, **arrays)
    return atomic_write_bytes(path, buffer.getvalue())

def load_feature(path):
    with np.load(path, allow_pickle=False) as z:
        if set(z.files) != KEYS:
            raise ValueError(f"Unexpected feature keys: {set(z.files) ^ KEYS}")
        data = {k: z[k].copy() for k in z.files}
    x, mask = data["x"], data["mask"].astype(bool)
    n = len(x)
    if x.shape != (n, N_FEAT) or mask.shape != (n, 4) or data["observed"].shape != (n, 4):
        raise ValueError("Wrong full-study feature shape")
    if data["interp"].shape != (n, 2) or any(data[k].shape != (n,) for k in ("t_ms", "src_t_ms", "src_frame")):
        raise ValueError("Wrong feature timing/interpolation schema")
    if (n < 2 or not np.isfinite(x).all() or not np.isfinite(data["t_ms"]).all()
            or not np.isfinite(data["src_t_ms"]).all() or np.any(np.diff(data["t_ms"]) <= 0)
            or np.any(np.diff(data["src_t_ms"]) < 0) or np.any(np.diff(data["src_frame"]) < 0)):
        raise ValueError("Invalid motion or timestamps")
    if not np.isfinite(data["shoulder_width_m"]) or float(data["shoulder_width_m"]) <= 0:
        raise ValueError("Invalid shoulder scale")
    data["mask"] = mask
    data["meta"] = json.loads(str(data["meta"]))
    return data

def hand_absence(z, margin=0.02, min_visibility=0.5):
    """Why is a hand missing? Uses MediaPipe pose wrist image position and visibility.

    in_frame_missing: the pose wrist is inside the picture and visible, yet no hand was detected
    (a likely detection miss). out_of_frame_missing: the wrist is outside the picture or not
    visible (the hand is probably really absent). Frames without a pose are counted separately.
    """
    mask = z["mask"].astype(bool)
    img, vis = z["pose_img"], z["pose_vis"]
    out = {}
    for name, col, wrist in (("left", 1, 15), ("right", 2, 16)):
        missing = ~mask[:, col]
        with_pose = missing & mask[:, 0]
        x, y, v = img[:, wrist, 0], img[:, wrist, 1], vis[:, wrist]
        inside = (x > margin) & (x < 1 - margin) & (y > margin) & (y < 1 - margin) & (np.nan_to_num(v) >= min_visibility)
        out[name] = {"frames": int(len(mask)), "detected": int(mask[:, col].sum()), "missing": int(missing.sum()),
                     "missing_no_pose": int((missing & ~mask[:, 0]).sum()),
                     "in_frame_missing": int((with_pose & inside).sum()),
                     "out_of_frame_missing": int((with_pose & ~inside).sum())}
    return out

def _convert(temp, final, meta, absence_cfg=None):
    with np.load(temp, allow_pickle=False) as z:
        observed = z["mask"].astype(bool)
        t_ms, src_t, frames, names = [z[k].copy() for k in ("t_ms", "src_t_ms", "src_frame", "blendshape_names")]
        raw_meta = json.loads(str(z["meta"]))
        absence = hand_absence(z, **(absence_cfg or {}))
    motion = clip_motion(temp, max_gap=meta["max_gap"])
    x, mask = motion["x"], motion["mask"].copy()
    if not np.isfinite(motion["shoulder_width_m"]) or motion["shoulder_width_m"] <= 0:
        raise ValueError("No valid shoulder scale")
    for j, sl in enumerate(PARTS.values()):
        mask[:, j] &= np.isfinite(x[:, sl]).all(1)
    if not mask[:, 0].any():
        raise ValueError("No valid body frames")
    x = np.where(expand_mask(mask), np.nan_to_num(x), 0).astype(np.float32)
    diagnostics = {k: raw_meta.get(k) for k in ("src_frames", "src_fps", "ts_cv", "rotation", "frame_hw",
                                                  "detect_ms_per_frame", "seconds")}
    full_meta = {**meta, "extraction": diagnostics, "hand_absence": absence}
    save_npz(final, x=x, mask=mask.astype(np.uint8), observed=observed.astype(np.uint8),
             interp=motion["interp"].astype(np.uint8), t_ms=t_ms, src_t_ms=src_t, src_frame=frames,
             shoulder_width_m=np.array(motion["shoulder_width_m"]), blend_names=names,
             meta=np.array(json.dumps(full_meta, sort_keys=True)))
    load_feature(final)

def extraction_spec(ctx):
    """Everything that defines a feature version. Any change gives a new version (never mixed)."""
    import mediapipe as mp
    from ..settings import extraction_config
    cfg = extraction_config(ctx.root)
    task = Path(getattr(ctx.args, "model_file", None) or cfg["model_file"])
    if not task.is_file():
        raise ValueError(f"MediaPipe model file missing: {task}. Run ./setup.sh (it restores it with a hash check)")
    if sha256_file(task) != cfg["model_sha256"]:
        raise ValueError("MediaPipe model file hash differs from config/extraction.yaml; refusing to mix feature versions")
    if mp.__version__ != cfg["version"]:
        raise ValueError(f"MediaPipe {mp.__version__} installed but config/extraction.yaml requires {cfg['version']}")
    spec = {"layout": "full208-v1", "fps": ctx.config["fps"], "max_gap": ctx.config["max_gap"],
            "model_sha256": cfg["model_sha256"], "mediapipe": mp.__version__, "landmarker": cfg["landmarker"],
            "running_mode": cfg["running_mode"],
            "implementation": {name: sha256_text_canonical(Path(__file__).resolve().parents[1] / name)
                               for name in ("features/extract.py", "features/normalize.py", "full/features.py", "full/extract_worker.py")}}
    return spec, task, cfg

def _extract_one(ctx, r, root, out, spec, version, task, cfg):
    import subprocess
    import sys
    target = out / f"{r['sha256']}.npz"
    meta = {**spec, "feature_version": version, "source_sha256": r["sha256"], "index": r["index"],
            "axes": "MediaPipe world body; shoulder-normalized body, wrist-relative hands in metres",
            "units": {"body": "shoulder_width", "hands": "MediaPipe metres", "face": "blendshape", "head": "degrees"}}
    temp = out / f".{r['sha256']}.extract.npz"
    request = out / f".{r['sha256']}.request.json"
    started = time.perf_counter()
    try:
        if target.exists():
            old = load_feature(target)
            if old["meta"]["feature_version"] != version or old["meta"]["source_sha256"] != r["sha256"]:
                raise ValueError("Feature identity changed; use a new workspace")
            return {"status": "existing", "seconds": 0.0, "frames": len(old["x"])}
        src = root / r["video_relpath"]
        if sha256_file(src) != r["sha256"]:
            raise ValueError("Source video bytes changed since manifest")
        save_json(request, {"video": str(src), "output": str(temp), "fps": spec["fps"], "mode": spec["running_mode"],
                            "landmarker": spec["landmarker"], "model": str(task), "meta": meta})
        env = dict(__import__("os").environ)
        env["PYTHONPATH"] = str(ctx.root / "src") + ((__import__("os").pathsep + env["PYTHONPATH"]) if env.get("PYTHONPATH") else "")
        env.setdefault("GLOG_minloglevel", "2")
        worker = subprocess.run([sys.executable, "-m", "bdsl.full.extract_worker", str(request)],
                                capture_output=True, text=True, env=env)
        if worker.returncode:
            raise ValueError(f"Fresh extraction worker failed ({worker.returncode}): {worker.stderr[-2000:]}")
        _convert(temp, target, meta, {"margin": cfg["wrist_in_frame_margin"], "min_visibility": cfg["wrist_min_visibility"]})
        data = load_feature(target)
        return {"status": "extracted", "seconds": time.perf_counter() - started, "frames": len(data["x"])}
    finally:
        # Only the generated, named intermediates are removed, never a source recording.
        if temp.exists():
            temp.unlink()
        if request.exists():
            request.unlink()

def extract(ctx):
    """P04: MediaPipe Holistic features for every unique video, several processes in parallel."""
    import threading
    from concurrent.futures import ThreadPoolExecutor, as_completed
    spec, task, cfg = extraction_spec(ctx)
    version = digest(spec)
    root = Path(getattr(ctx.args, "video_root", None) or ctx.settings["dataset"]["video_dir"])
    rows = read_csv(ctx.source("data/split_draft.csv"))
    unique = [r for r in rows if r["index"] == r["canonical_index"]]
    if getattr(ctx.args, "benchmark", False):
        eligible = sorted([r for r in unique if r["split"] != "test"], key=lambda r: float(r["duration_s"]))
        unique = [eligible[i] for i in sorted({0, len(eligible) // 2, len(eligible) - 1})]
    out = ctx.path("features/by_sha")
    out.mkdir(parents=True, exist_ok=True)
    if ctx.path("data/DATA_FREEZE.json").exists() and any(not (out / f"{r['sha256']}.npz").exists() for r in unique):
        raise ValueError("Cannot extend a frozen feature set; use a new workspace")
    for stale in out.glob(".*"):  # intermediates left by a killed run; never a finished feature file
        stale.unlink()
    workers = int(getattr(ctx.args, "workers", None) or ctx.settings["hardware"]["extract_workers"])
    lock = threading.Lock()
    failures, timings = [], []
    todo = [r for r in unique if not (out / f"{r['sha256']}.npz").exists()]
    print(f"[extract] feature version {version[:12]}: {len(unique) - len(todo)} already done, "
          f"{len(todo)} to extract with {workers} MediaPipe processes", flush=True)
    t0 = time.perf_counter()
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(_extract_one, ctx, r, root, out, spec, version, task, cfg): r for r in todo}
        for future in as_completed(futures):
            r = futures[future]
            with lock:
                done += 1
                try:
                    result = future.result()
                    timings.append({"sha256": r["sha256"], "index": r["index"], "frames": result["frames"],
                                    "seconds": round(result["seconds"], 3)})
                except Exception as e:  # every failure is recorded, never skipped silently
                    failures.append({"sha256": r["sha256"], "index": r["index"], "error": f"{type(e).__name__}: {e}"})
                if done % 25 == 0 or done == len(todo):
                    rate = done / max(time.perf_counter() - t0, 1e-9)
                    left = (len(todo) - done) / rate if rate else float("nan")
                    print(f"[extract] {done}/{len(todo)} videos, {len(failures)} failed, "
                          f"about {left / 60:.0f} min left", flush=True)
                    write_csv(ctx.path("qc/extraction_failures.csv"), failures, ["sha256", "index", "error"])
                    write_csv(ctx.path("qc/extraction_timing.csv"), timings, ["sha256", "index", "frames", "seconds"])
    write_csv(ctx.path("qc/extraction_failures.csv"), failures, ["sha256", "index", "error"])
    write_csv(ctx.path("qc/extraction_timing.csv"), timings, ["sha256", "index", "frames", "seconds"])
    # Rebuild the successful inventory from actual files, including earlier resumed runs.
    inventory = []
    for r in [x for x in rows if x["index"] == x["canonical_index"]]:
        p = out / f"{r['sha256']}.npz"
        if p.exists():
            d = load_feature(p)
            if d["meta"]["feature_version"] != version or d["meta"]["source_sha256"] != r["sha256"]:
                raise ValueError("Inventory contains a different feature identity; use a new workspace")
            inventory.append({"sha256": r["sha256"], "index": r["index"], "feature_sha256": sha256_file(p),
                              "frames": len(d["x"]), "feature_version": d["meta"]["feature_version"]})
    write_csv(ctx.path("data/features.csv"), inventory, ["sha256", "index", "feature_sha256", "frames", "feature_version"])
    result = {"expected_unique": len({r["sha256"] for r in rows}), "available": len(inventory),
              "failed_this_call": len(failures), "failures_file": "qc/extraction_failures.csv",
              "feature_version": version, "workers": workers,
              "minutes_this_call": round((time.perf_counter() - t0) / 60, 1),
              "benchmark_only": bool(getattr(ctx.args, "benchmark", False))}
    status = "BENCHMARK_PASS" if result["benchmark_only"] and not failures else (
        "PASS" if not failures and len(inventory) == result["expected_unique"] else "INCOMPLETE")
    ctx.record("P04_extract", status, **result)
    result["status"] = status
    return result

def qc(ctx):
    inventory = read_csv(ctx.source("data/features.csv"))
    cover, signatures = [], defaultdict(list)
    absence_totals = {"left": {}, "right": {}}
    for r in inventory:
        data = load_feature(ctx.source(f"features/by_sha/{r['sha256']}.npz"))
        x, mask, obs = data["x"], data["mask"], data["observed"].astype(bool)
        if sha256_file(ctx.source(f"features/by_sha/{r['sha256']}.npz")) != r["feature_sha256"]:
            raise ValueError("Feature bytes changed")
        row = {"index": r["index"], "sha256": r["sha256"], "frames": len(x),
               "duration_s": float(data["t_ms"][-1] - data["t_ms"][0]) / 1000,
               "interp_left": float(data["interp"][:, 0].mean()), "interp_right": float(data["interp"][:, 1].mean()),
               "shoulder_width_m": float(data["shoulder_width_m"])}
        for j, part in enumerate(PARTS):
            row[f"coverage_{part}"] = float(mask[:, j].mean())
            row[f"observed_{part}"] = float(obs[:, j].mean())
        row["coverage_any_hand"] = float((mask[:, 1] | mask[:, 2]).mean())
        absence = data["meta"].get("hand_absence")
        if absence:
            for side, stats in absence.items():
                row[f"{side}_in_frame_missing"] = stats["in_frame_missing"]
                row[f"{side}_out_of_frame_missing"] = stats["out_of_frame_missing"]
                for k, v in stats.items():
                    absence_totals[side][k] = absence_totals[side].get(k, 0) + v
        cover.append(row)
        # Conservative exact quantized temporal fingerprints, not a claim of exhaustive overlap recall.
        for t in range(0, len(x) - 23, 8):
            window = x[t:t + 24, :153]
            if mask[t:t + 24, :3].all() and float(window.std()) > 1e-4:
                signature = digest(np.round(window, 4).tolist())
                signatures[signature].append((r["index"], t))
    links = {}
    for occurrences in signatures.values():
        for a, ta in occurrences:
            for b, tb in occurrences:
                if int(a) < int(b):
                    links[(a, b)] = {"index_a": a, "index_b": b, "start_a": ta, "start_b": tb,
                                      "evidence": "exact_quantized_24_frame_body_hand_fingerprint",
                                      "join_conservatively": True, "human_confirmed_recording": False}
    write_csv(ctx.path("qc/coverage.csv"), cover)
    write_csv(ctx.path("qc/segment_candidates.csv"), links.values(),
              ["index_a", "index_b", "start_a", "start_b", "evidence", "join_conservatively", "human_confirmed_recording"])
    def quantiles(key):
        values = [r[key] for r in cover if r.get(key) is not None]
        return {q: round(float(np.quantile(values, p)), 4) for q, p in (("p10", .1), ("median", .5), ("p90", .9))} if values else None
    result = {"features_checked": len(cover), "segment_candidates": len(links),
              "coverage": {part: quantiles(f"coverage_{part}") for part in PARTS},
              "any_hand_coverage": quantiles("coverage_any_hand"),
              "clips_any_hand_below_50pct": sum(r["coverage_any_hand"] < .5 for r in cover),
              "clips_no_hand_at_all": sum(r["coverage_any_hand"] == 0 for r in cover),
              "hand_absence_totals": absence_totals,
              "hand_absence_meaning": ("in_frame_missing = pose wrist inside the picture and visible but no hand "
                                       "detected (likely detection miss); out_of_frame_missing = wrist outside "
                                       "the picture or not visible (hand probably really absent)."),
              "segment_recall": "UNKNOWN", "signer_disjoint": "UNKNOWN", "mirroring_validation": "NOT_PERFORMED",
              "limitations": "Quantized target fingerprints can miss shared recordings. Conservative candidate unions do not prove recording identity."}
    save_json(ctx.path("qc/QC_REPORT.json"), result)
    ctx.record("P04_qc", "PASS", **result)
    return result

def finalize_data(ctx):
    from .data import split
    split(ctx, finalize=False)  # incorporate conservative segment links before fitting anything
    rows = read_csv(ctx.source("data/split_draft.csv"))
    features = {r["sha256"]: r for r in read_csv(ctx.source("data/features.csv"))}
    missing = sorted({r["sha256"] for r in rows} - set(features))
    if missing:
        ctx.record("P04_freeze", "INCOMPLETE", missing_hashes=missing)
        raise ValueError(f"{len(missing)} unique targets missing; repair failures before freezing")
    if not ctx.source("qc/QC_REPORT.json").exists():
        raise ValueError("QC must run before data freeze")
    versions = {r["feature_version"] for r in features.values()}
    if len(versions) != 1:
        raise ValueError("Mixed feature versions cannot be frozen together")
    for sha, r in features.items():
        path = ctx.source(f"features/by_sha/{sha}.npz")
        if sha256_file(path) != r["feature_sha256"]:
            raise ValueError("Feature payload changed after QC/inventory")
        d = load_feature(path)
        if d["meta"]["feature_version"] != r["feature_version"] or d["meta"]["source_sha256"] != sha:
            raise ValueError("Feature provenance differs from inventory")
    for r in rows:
        r["feature_sha256"] = features[r["sha256"]]["feature_sha256"]
        r["frames"] = features[r["sha256"]]["frames"]
    write_csv(ctx.path("data/split.csv"), rows)
    for name in ("train", "val", "test"):
        write_csv(ctx.path(f"data/{name}.csv"), [r for r in rows if r["split"] == name], list(rows[0]))
    files = ("data/paired_manifest.csv", "data/manifest.csv", "data/split.csv", "data/features.csv", "data/groups.csv",
             "data/train.csv", "data/val.csv", "data/test.csv")
    hashes = {name: sha256_text_canonical(ctx.source(name)) for name in files}
    annotation = read_json(ctx.source("data/PAIR_PROVENANCE.json"))
    info = {"schema": "full-data-freeze-v1", "status": "READY", "at": utc(), "files": hashes,
            "data_hash": digest([hashes["data/paired_manifest.csv"], hashes["data/manifest.csv"]]),
            "split_hash": hashes["data/split.csv"], "feature_hash": hashes["data/features.csv"],
            "annotation_hash": digest({k: v for k, v in annotation.items() if k != "at"}), "unique_videos": len(features),
            "qc": read_json(ctx.source("qc/QC_REPORT.json")), "test_evaluated": False}
    save_json(ctx.path("data/DATA_FREEZE.json"), info)
    ctx.record("P04_freeze", "PASS", **info)
    return info

def fit_scaler(clips):
    count = np.zeros(N_FEAT)
    total, squares = np.zeros(N_FEAT), np.zeros(N_FEAT)
    for d in clips:
        mask = expand_mask(d["mask"]).astype(float)
        x = d["x"].astype(float)
        count += mask.sum(0)
        total += (x * mask).sum(0)
        squares += (x * x * mask).sum(0)
    mean = total / np.maximum(count, 1)
    sd = np.sqrt(np.maximum(squares / np.maximum(count, 1) - mean * mean, 1e-6))
    return mean.astype(np.float32), sd.astype(np.float32), count

def preprocess(ctx):
    frozen = ctx.frozen()
    train = ctx.rows("train", canonical=True)
    if not train:
        raise ValueError("No training videos")
    mean, sd, count = fit_scaler(load_feature(ctx.source(f"features/by_sha/{r['sha256']}.npz")) for r in train)
    save_npz(ctx.path("preprocessing/standardizer.npz"), mean=mean, sd=sd, count=count)
    from ..models.text2gloss import Vocab
    all_train = ctx.rows("train")
    reps = [r for r in all_train if yes(r["model_a_rep"])]
    vocabs = {"gloss": Vocab([w for r in all_train for w in r["gloss_norm"].split()]).itos,
              "bangla": Vocab([w for r in reps for w in r["bangla_norm"].split()]).itos}
    save_json(ctx.path("preprocessing/vocab.json"), vocabs)
    lengths = [int(r["frames"]) for r in train]
    policy = {"source_token_guard": ctx.config["max_source_tokens"], "output_token_guard": ctx.config["max_output_tokens"],
              "predicted_frame_guard": round(ctx.config["max_seconds"] * ctx.config["fps"]),
              "train_duration_quartiles": (np.quantile(lengths, [.25, .5, .75]) / ctx.config["fps"]).tolist(),
              "no_training_truncation": True, "no_oracle_inference_duration": True,
              "train_frame_max": max(lengths), "train_fitted": True}
    save_json(ctx.path("preprocessing/LENGTH_POLICY.json"), policy)
    info = {"fit_split": "train", "train_canonical_count": len(train), "model_a_train_representatives": len(reps),
            "vocab_hash": digest(vocabs), "standardizer_hash": sha256_file(ctx.path("preprocessing/standardizer.npz")),
            "length_policy_hash": digest(policy), "data_hash": frozen["data_hash"]}
    info["preprocess_hash"] = digest(info)
    save_json(ctx.path("preprocessing/PREPROCESS.json"), info)
    ctx.record("P05", "PASS", **info)
    return info
