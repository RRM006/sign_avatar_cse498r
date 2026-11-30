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

def _convert(temp, final, meta):
    with np.load(temp, allow_pickle=False) as z:
        observed = z["mask"].astype(bool)
        t_ms, src_t, frames, names = [z[k].copy() for k in ("t_ms", "src_t_ms", "src_frame", "blendshape_names")]
    motion = clip_motion(temp, max_gap=meta["max_gap"])
    x, mask = motion["x"], motion["mask"].copy()
    if not np.isfinite(motion["shoulder_width_m"]) or motion["shoulder_width_m"] <= 0:
        raise ValueError("No valid shoulder scale")
    for j, sl in enumerate(PARTS.values()):
        mask[:, j] &= np.isfinite(x[:, sl]).all(1)
    if not mask[:, 0].any():
        raise ValueError("No valid body frames")
    x = np.where(expand_mask(mask), np.nan_to_num(x), 0).astype(np.float32)
    save_npz(final, x=x, mask=mask.astype(np.uint8), observed=observed.astype(np.uint8),
             interp=motion["interp"].astype(np.uint8), t_ms=t_ms, src_t_ms=src_t, src_frame=frames,
             shoulder_width_m=np.array(motion["shoulder_width_m"]), blend_names=names,
             meta=np.array(json.dumps(meta, sort_keys=True)))
    load_feature(final)

def extract(ctx):
    import mediapipe as mp
    import yaml
    import subprocess
    import sys
    cfg = yaml.safe_load((ctx.root / "configs/base.yaml").read_text(encoding="utf-8"))
    task = Path(ctx.args.model_file or ctx.root / "shared/models/holistic_landmarker.task")
    if not task.is_file() or sha256_file(task) != cfg["mediapipe"]["model_sha256"]:
        raise ValueError("Existing approved MediaPipe asset missing/hash mismatch; nothing downloaded")
    fps, max_gap = ctx.config["fps"], ctx.config["max_gap"]
    spec = {"layout": "full208-v1", "fps": fps, "max_gap": max_gap,
            "model_sha256": sha256_file(task), "mediapipe": mp.__version__, "landmarker": cfg["features"]["landmarker"],
            "implementation": {name: sha256_text_canonical(ctx.root / f"src/bdsl/{name}")
                               for name in ("features/extract.py", "features/normalize.py", "full/features.py", "full/extract_worker.py")}}
    version = digest(spec)
    root = Path(ctx.args.video_root or ctx.root / "dataset/initial_dataset/SIGN_LANGUAGE_DATA")
    rows = read_csv(ctx.source("data/split_draft.csv"))
    unique = [r for r in rows if r["index"] == r["canonical_index"]]
    if getattr(ctx.args, "benchmark", False):
        eligible = sorted([r for r in unique if r["split"] != "test"], key=lambda r: float(r["duration_s"]))
        unique = [eligible[i] for i in sorted({0, len(eligible) // 2, len(eligible) - 1})]
    completed, failures, timings = [], [], []
    out = ctx.path("features/by_sha")
    out.mkdir(parents=True, exist_ok=True)
    for r in unique:
        target = out / f"{r['sha256']}.npz"
        started = time.perf_counter()
        meta = {**spec, "feature_version": version, "source_sha256": r["sha256"], "index": r["index"],
                "axes": "MediaPipe world body; shoulder-normalized body, wrist-relative hands in metres",
                "units": {"body": "shoulder_width", "hands": "MediaPipe metres", "face": "blendshape", "head": "degrees"}}
        temp = out / f".{r['sha256']}.extract.npz"
        request = out / f".{r['sha256']}.request.json"
        try:
            if target.exists():
                old = load_feature(target)
                if old["meta"]["feature_version"] != version or old["meta"]["source_sha256"] != r["sha256"]:
                    raise ValueError("Feature identity changed; use a new version output root")
            else:
                if ctx.path("data/DATA_FREEZE.json").exists():
                    raise ValueError("Cannot extend a frozen feature set; use a new version root")
                src = root / r["video_relpath"]
                if sha256_file(src) != r["sha256"]:
                    raise ValueError("Source video bytes changed since manifest")
                save_json(request, {"video": str(src), "output": str(temp), "fps": fps,
                                    "landmarker": spec["landmarker"], "model": str(task), "meta": meta})
                worker = subprocess.run([sys.executable, "-m", "bdsl.full.extract_worker", str(request)],
                                        capture_output=True, text=True)
                if worker.returncode:
                    raise ValueError(f"Fresh extraction worker failed ({worker.returncode}): {worker.stderr[-2000:]}")
                _convert(temp, target, meta)
            data = load_feature(target)
            completed.append({"sha256": r["sha256"], "index": r["index"], "feature_sha256": sha256_file(target),
                              "frames": len(data["x"]), "feature_version": version})
            timings.append({"sha256": r["sha256"], "frames": len(data["x"]), "seconds": time.perf_counter() - started})
        except Exception as e:
            failures.append({"sha256": r["sha256"], "index": r["index"], "error": f"{type(e).__name__}: {e}"})
        finally:
            # Only the generated, named intermediate is removed, never a source recording.
            if temp.exists():
                temp.unlink()
            if request.exists():
                request.unlink()
        write_csv(ctx.path("qc/extraction_failures.csv"), failures, ["sha256", "index", "error"])
        write_csv(ctx.path("qc/extraction_timing.csv"), timings, ["sha256", "frames", "seconds"])
    # Rebuild the successful inventory from actual files, including earlier resumed chunks.
    inventory = []
    for r in [x for x in rows if x["index"] == x["canonical_index"]]:
        p = out / f"{r['sha256']}.npz"
        if p.exists():
            d = load_feature(p)
            if d["meta"]["feature_version"] != version or d["meta"]["source_sha256"] != r["sha256"]:
                raise ValueError("Inventory contains a different feature identity; use a new version root")
            inventory.append({"sha256": r["sha256"], "index": r["index"], "feature_sha256": sha256_file(p),
                              "frames": len(d["x"]), "feature_version": d["meta"]["feature_version"]})
    write_csv(ctx.path("data/features.csv"), inventory, ["sha256", "index", "feature_sha256", "frames", "feature_version"])
    result = {"expected_unique": len({r["sha256"] for r in rows}), "available": len(inventory),
              "failed_this_call": failures, "feature_version": version, "benchmark_only": bool(ctx.args.benchmark)}
    status = "BENCHMARK_PASS" if ctx.args.benchmark and not failures else (
        "PASS" if not failures and len(inventory) == result["expected_unique"] else "INCOMPLETE")
    ctx.record("P04_extract", status, **result)
    return result

def qc(ctx):
    inventory = read_csv(ctx.source("data/features.csv"))
    cover, signatures = [], defaultdict(list)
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
    result = {"features_checked": len(cover), "segment_candidates": len(links),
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
        write_csv(ctx.path(f"data/{name}.csv"), [r for r in rows if r["split"] == name])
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
