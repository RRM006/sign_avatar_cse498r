"""P06-P10: one resumable per-seed trainer and free-running validation for all families."""
from __future__ import annotations
import copy
import math
import random
import time
from pathlib import Path
import numpy as np
import torch
from torch.nn import functional as F
from ..io import atomic_write_bytes, canonical_text_bytes, sha256_file
from ..device import resolve_device, device_info
from ..models.text2gloss import Seq2Seq, BOS, EOS, UNK, beam_decode
from ..models.gloss2motion import masked_loss, value_weights
from ..features.normalize import expand_mask
from ..eval.motion_metrics import resample
from ..eval.text_metrics import wer
from .common import digest, read_json, read_csv, save_json, write_csv, utc, clean
from .dataset import Data, batches
from .motion_models import build_motion
from .foundation import snapshot_code, scoped_digest, TRAINING_CODE, EVALUATION_CODE
from .registry import upsert_seed_run
from ..settings import result_config

def code_digest(root, scope="training"):
    """Digest of the code that defines a trained model ("training") or its evaluation ("evaluation")."""
    return scoped_digest(root, {"training": TRAINING_CODE, "evaluation": EVALUATION_CODE}[scope])

def atomic_checkpoint(path, value):
    import io
    b = io.BytesIO()
    torch.save(value, b)
    atomic_write_bytes(path, b.getvalue())

def get_rng(generator):
    state = np.random.get_state()
    return {"torch": torch.get_rng_state(), "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [],
            "python": random.getstate(), "numpy": [state[0], state[1].tolist(), state[2], state[3], state[4]],
            "batches": generator.get_state()}
def restore_rng(state, generator):
    torch.set_rng_state(state["torch"].cpu())
    if state["cuda"] and torch.cuda.is_available():
        torch.cuda.set_rng_state_all([v.cpu() for v in state["cuda"]])
    random.setstate(state["python"])
    n = state["numpy"]
    np.random.set_state((n[0], np.asarray(n[1], dtype=np.uint32), n[2], n[3], n[4]))
    generator.set_state(state["batches"].cpu())

def make_model(name, data, config):
    if name == "model_a":
        return Seq2Seq(len(data.bangla), len(data.gloss), **config["model_a"])
    return build_motion(name, len(data.gloss), config)

def text_logits(model, src, lengths, targets, teacher_forcing):
    memory, projected, mask, hidden = model.encode(src, lengths)
    previous = torch.full((len(src),), BOS, dtype=torch.long, device=src.device)
    output = []
    for t in range(targets.shape[1]):
        logits, hidden = model.step(previous, hidden, memory, projected, mask)
        output.append(logits)
        previous = torch.where(torch.rand(len(src), device=src.device) < teacher_forcing,
                               targets[:, t], logits.argmax(-1))
    return torch.stack(output, 1)

@torch.no_grad()
def predict_text(model, data, row, device):
    src = data.encode(row["bangla_norm"], data.bangla)
    beam = min(4, len(data.gloss))
    ids = beam_decode(model, src, beam, data.policy["output_token_guard"])
    return {"tokens": data.gloss.decode(ids), "guard_hit": EOS not in ids,
            "source_oov": sum(i == UNK for i in src)}

@torch.no_grad()
def predict_motion(model, data, row, device, gloss=None):
    text = row["gloss_norm"] if gloss is None else gloss
    ids = data.encode(text, data.gloss)
    result = model.infer(torch.tensor([ids], dtype=torch.long, device=device),
                         data.policy["predicted_frame_guard"])[0]
    z = result.pop("z").detach().cpu().numpy()
    if not np.isfinite(z).all() or len(z) < 2:
        raise ValueError("Model emitted an invalid motion")
    return {**result, "z": z, "x": data.std.invert(z), "source_oov": sum(i == UNK for i in ids)}

@torch.no_grad()
def predict_motion_batch(model, data, rows, device, glosses=None):
    """Same as predict_motion for several rows at once (padding is masked; results are exact up to
    floating-point rounding). Progressive decoding runs all rows in lockstep and stops each row on
    its own predicted counter."""
    texts = [r["gloss_norm"] for r in rows] if glosses is None else list(glosses)
    seqs = [data.encode(t, data.gloss) for t in texts]
    tokens = torch.zeros(len(seqs), max(map(len, seqs)), dtype=torch.long, device=device)
    for i, ids in enumerate(seqs):
        tokens[i, :len(ids)] = torch.tensor(ids, device=device)
    guard = data.policy["predicted_frame_guard"]
    if hasattr(model, "infer_batch"):
        results = model.infer_batch(tokens, guard)
    else:
        results = model.infer(tokens, guard)
    out = []
    for ids, result in zip(seqs, results):
        result = dict(result)
        z = result.pop("z").detach().cpu().numpy()
        if not np.isfinite(z).all() or len(z) < 2:
            raise ValueError("Model emitted an invalid motion")
        out.append({**result, "z": z, "x": data.std.invert(z), "source_oov": sum(i == UNK for i in ids)})
    return out

def validate_model(model, name, data, rows, device):
    model.eval()
    if name == "model_a":
        references, hypotheses = [], []
        for r in rows:
            references.append(r["gloss_norm"].split())
            hypotheses.append(predict_text(model, data, r, device)["tokens"])
        if not rows:
            raise ValueError("Validation is empty")
        return wer(references, hypotheses), {"wer": wer(references, hypotheses)}
    errors = []
    guard_hits = 0
    size = int(data.ctx.config.get("validation_batch", 1))
    predictions = []
    for start in range(0, len(rows), size):
        predictions += predict_motion_batch(model, data, rows[start:start + size], device)
    for r, prediction in zip(rows, predictions):
        target = data.feature(r["sha256"])
        aligned = resample(prediction["z"], len(target["z"]))
        valid = expand_mask(target["mask"])
        weights = value_weights(data.ctx.config["loss"]["hand_weight"]).numpy()
        position = float((np.abs(aligned - target["z"]) * valid * weights).sum() / max((valid * weights).sum(), 1))
        adjacent = valid[1:] & valid[:-1]
        velocity = float((np.abs(np.diff(aligned, axis=0) - np.diff(target["z"], axis=0)) * adjacent * weights).sum()
                         / max((adjacent * weights).sum(), 1))
        duration = abs(math.log(len(prediction["z"])) - math.log(len(target["z"])))
        w = data.ctx.config["selection"]
        errors.append((w["position"] * position + w["velocity"] * velocity + w["log_duration"] * duration,
                       position, velocity, duration))
        guard_hits += int(prediction["guard_hit"])
    if not errors:
        raise ValueError("Validation is empty")
    means = np.mean(errors, axis=0)
    return float(means[0]), {"selection": float(means[0]), "position_aligned": float(means[1]),
                            "velocity_aligned": float(means[2]), "log_duration": float(means[3]),
                            "guard_hits": guard_hits, "n": len(rows),
                            "inference": "native predicted duration/counter, no target length passed"}

def registry_row(meta, status, score=None, note=""):
    f = meta["fingerprints"]
    return {"run_id": meta["run_id"], "model": meta["model"], "seed": meta["seed"], "status": status,
            **{k: f[k] for k in ("config_hash", "data_hash", "split_hash", "feature_hash", "annotation_hash")},
            "code_content_sha256": f["code_content_sha256"], "code_snapshot_sha256": meta["code_snapshot_sha256"],
            "git_commit": meta["code"].get("commit"), "dirty": meta["code"].get("dirty"),
            "metrics": clean(score or {}), "started_utc": meta["created_utc"],
            "finished_utc": utc() if status == "completed" else "", "notes": note}

def train_seed(ctx, name, seed, deadline, resume=None):
    config = copy.deepcopy(ctx.config)
    data = Data(ctx)
    train = data.rows("train", text=name == "model_a")
    validation = data.rows("val", text=name == "model_a")
    engineering = bool(getattr(ctx.args, "overfit", 0))
    if engineering:
        train = train[:ctx.args.overfit]
        validation = train
    if not train or not validation:
        raise ValueError("Empty train/validation population")
    requested = getattr(ctx.args, "device", "auto")
    device, note = resolve_device(requested)
    if requested == "cuda" and device.type != "cuda":
        raise ValueError("CUDA explicitly required but unavailable; CPU training was not silently substituted")
    fingerprints = ctx.fingerprints() | {"config_hash": digest(result_config(config)), "code_content_sha256": code_digest(ctx.root)}
    fingerprints.update(training_population_hash=digest([r["index"] for r in train]),
                        validation_population_hash=digest([r["index"] for r in validation]))
    torch.manual_seed(seed); np.random.seed(seed); random.seed(seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(seed)
    generator = torch.Generator().manual_seed(seed)
    model = make_model(name, data, config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config["learning_rate"], weight_decay=config["weight_decay"])
    import secrets
    run_id = f"labpc_{name}_seed{seed}_{utc().replace(':','').replace('-','')}_{secrets.token_hex(3)}"
    run_dir = ctx.path(f"runs/{name}/seed{seed}/{run_id}")
    if resume == "auto":
        options = sorted(ctx.path(f"runs/{name}/seed{seed}").glob("*/run.json"))
        resume = options[-1].parent if options else None
        if resume is not None:
            latest = read_json(resume / "run.json")
            if latest["status"] == "failed" or latest["fingerprints"] != fingerprints:
                # A failed run or one made with different code/data/config is kept as evidence and
                # never continued; a new run starts. (A completed run with the same identity is reused.)
                print(f"[train] {name} seed {seed}: latest run {resume.name} is {latest['status']} "
                      f"{'with a different identity' if latest['fingerprints'] != fingerprints else ''}; starting a new run",
                      flush=True)
                resume = None
    elif resume == "new":
        resume = None
    if resume:
        run_dir = Path(resume)
        meta = read_json(run_dir / "run.json")
        if meta["model"] != name or meta["seed"] != seed or meta["fingerprints"] != fingerprints:
            raise ValueError("Resume identities/config/source/data differ; choose a new run ID")
        if sha256_file(run_dir / "source.zip") != meta["code_snapshot_sha256"]:
            raise ValueError("Pinned run source archive changed")
        if meta["status"] == "completed":
            return {"run_dir": str(run_dir), "status": "completed", "already_complete": True}
    else:
        run_dir.mkdir(parents=True, exist_ok=False)
        source = snapshot_code(ctx.root, run_dir / "source.zip")
        if code_digest(ctx.root) != fingerprints["code_content_sha256"]:
            raise ValueError("Code changed while preparing the run snapshot")
        meta = {"run_id": run_id, "model": name, "seed": seed, "created_utc": utc(), "status": "running",
                "engineering_subset": ctx.subset is not None,
                "fingerprints": fingerprints, "config": config, "code": source["code"],
                "code_snapshot_sha256": source["snapshot_sha256"], "label_source": "finalsheet2_names",
                "synthetic_input": True, "engineering_check": engineering,
                "device": device_info(device), "device_note": note, "parameters": sum(p.numel() for p in model.parameters())}
        from ..provenance import installed_packages
        import platform, sys
        meta["environment"] = {"python": sys.version, "platform": platform.platform(), "packages": installed_packages()}
        save_json(run_dir / "run.json", meta)
    registry = ctx.path("registry.csv")
    def register(status, score=None, note=""):
        row = registry_row(meta, status, score, note)
        upsert_seed_run(registry, row)
        # The owner PC additionally keeps its requested cross-project experiment registry.
    register("running")
    state = {"epoch": 0, "cursor": 0, "order": [], "steps": 0, "seconds": 0.0,
             "best": None, "bad_epochs": 0, "history": [], "train_sum": 0.0, "train_n": 0}
    checkpoint = run_dir / "last.pt"
    if checkpoint.exists():
        ck = torch.load(checkpoint, map_location=device, weights_only=True)
        if ck["fingerprints"] != fingerprints:
            raise ValueError("Checkpoint fingerprints changed")
        model.load_state_dict(ck["model"]); optimizer.load_state_dict(ck["optimizer"])
        state = ck["state"]
        restore_rng(ck["rng"], generator)
    base_seconds, call_started = state["seconds"], time.perf_counter()
    def save_checkpoint(path):
        state["seconds"] = base_seconds + time.perf_counter() - call_started
        atomic_checkpoint(path, {"model": model.state_dict(), "optimizer": optimizer.state_dict(),
                                  "state": state, "rng": get_rng(generator), "fingerprints": fingerprints})
    try:
        while state["epoch"] < config["epochs"] and state["bad_epochs"] < config["patience"]:
            if not state["order"]:
                state["order"] = batches(train, config, generator, text=name == "model_a")
                state["cursor"] = 0
            teacher = config["teacher_forcing_start"] + (config["teacher_forcing_end"] - config["teacher_forcing_start"]) * min(state["epoch"] / max(config["epochs"] - 1, 1), 1)
            model.train()
            while state["cursor"] < len(state["order"]):
                window, amount, cursor = [], 0, state["cursor"]
                while cursor < len(state["order"]) and amount < config["effective_batch"]:
                    window.append(state["order"][cursor]); amount += len(window[-1]); cursor += 1
                optimizer.zero_grad(set_to_none=True)
                for ids in window:
                    rows = [train[i] for i in ids]
                    if name == "model_a":
                        src, lens, _, target = data.text_batch(rows, device)
                        logits = text_logits(model, src, lens, target, teacher)
                        loss = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), target.reshape(-1), ignore_index=0)
                    else:
                        tokens, lengths, target, mask = data.motion_batch(rows, device)
                        pred, log_len, extra = model.training_output(tokens, lengths, target, teacher)
                        spec = config["loss"]
                        loss, _ = masked_loss(pred, target, mask, lengths, log_len,
                                              value_weights(spec["hand_weight"]).to(device), spec["lambda_vel"], spec["lambda_len"])
                        loss = loss + spec["lambda_counter"] * extra.get("counter_loss", 0)
                    if not torch.isfinite(loss):
                        raise ValueError("Nonfinite training loss")
                    (loss * len(rows) / amount).backward()
                    state["train_sum"] += float(loss.detach()) * len(rows)
                    state["train_n"] += len(rows)
                torch.nn.utils.clip_grad_norm_(model.parameters(), config["clip_grad"])
                optimizer.step()
                state["cursor"] = cursor
                state["steps"] += 1
                if state["steps"] % config["checkpoint_steps"] == 0:
                    save_checkpoint(checkpoint)
                step_cap = getattr(ctx.args, "max_steps", None)
                if time.monotonic() >= deadline or (step_cap and state["steps"] >= step_cap):
                    save_checkpoint(checkpoint)
                    meta.update(status="interrupted", seconds=state["seconds"], interruption="session_or_step_budget")
                    save_json(run_dir / "run.json", meta)
                    register("interrupted", note="Resumable budget/session stop, not convergence")
                    return {"run_dir": str(run_dir), "status": "interrupted"}
            score, diagnostics = validate_model(model, name, data, validation, device)
            if not math.isfinite(score):
                raise ValueError("Nonfinite validation selection score")
            state["epoch"] += 1
            improved = state["best"] is None or score < state["best"]
            state["best"] = score if improved else state["best"]
            state["bad_epochs"] = 0 if improved else state["bad_epochs"] + 1
            state["history"].append({"epoch": state["epoch"], "train_loss": state["train_sum"] / max(state["train_n"], 1),
                                     "validation_score": score, "teacher_forcing": teacher, **diagnostics})
            state.update(order=[], cursor=0, train_sum=0.0, train_n=0)
            if improved:
                save_checkpoint(run_dir / "best.pt")
            save_checkpoint(checkpoint)
            write_csv(run_dir / "curves.csv", state["history"])
            print(f"[train] {name} seed {seed} epoch {state['epoch']}/{config['epochs']}: "
                  f"train loss {state['history'][-1]['train_loss']:.4f}, validation score {score:.4f}"
                  f"{' (best)' if improved else ''}, no improvement for {state['bad_epochs']}/{config['patience']} epochs, "
                  f"{(base_seconds + time.perf_counter() - call_started) / 60:.1f} min", flush=True)
        meta.update(status="completed", seconds=state["seconds"], best_validation=state["best"],
                    completed_utc=utc(), epochs=state["epoch"], completion_reason="early_stop" if state["bad_epochs"] >= config["patience"] else "epoch_limit")
        save_json(run_dir / "run.json", meta)
        register("completed", {"best_validation": state["best"]})
        return {"run_dir": str(run_dir), "status": "completed"}
    except torch.cuda.OutOfMemoryError as e:
        # The last saved checkpoint stays valid; the run is not marked failed.
        meta.update(status="interrupted", interruption="cuda_out_of_memory", error=f"{type(e).__name__}: {e}")
        save_json(run_dir / "run.json", meta)
        register("interrupted", note="CUDA out of memory")
        raise RuntimeError("GPU out of memory. Another program may be using the GPU (check nvidia-smi). "
                           "If not, lower hardware.frame_budget in config/lab_pc.yaml and start a new run "
                           "with ./train.sh --fresh (see docs/TROUBLESHOOTING.md).") from e
    except Exception as e:
        meta.update(status="failed", error=f"{type(e).__name__}: {e}")
        save_json(run_dir / "run.json", meta)
        register("failed", note=meta["error"])
        raise

def train(ctx, name):
    seeds = list(ctx.args.seeds or ctx.config["seeds"])
    if ctx.args.resume not in (None, "auto", "new") and len(seeds) != 1:
        raise ValueError("An explicit resume path requires exactly one seed")
    seconds = ctx.args.session_seconds if getattr(ctx.args, "session_seconds", None) is not None else ctx.config["session_seconds"]
    deadline = time.monotonic() + seconds if seconds and seconds > 0 else float("inf")
    results = []
    for seed in seeds:
        if time.monotonic() >= deadline:
            break
        result = train_seed(ctx, name, seed, deadline, ctx.args.resume)
        results.append(result)
        if result["status"] != "completed":
            break
    complete = len(results) == len(seeds) and all(r["status"] == "completed" for r in results)
    stage_status = "ENGINEERING_ONLY" if ctx.args.overfit else (
        "PASS" if complete and set(seeds) == {42, 43, 44} else "INCOMPLETE")
    ctx.record("P06" if name == "model_a" else {"model_b": "P07", "attn_bigru": "P08", "progressive": "P09"}[name],
               stage_status,
               runs=results, requested_seeds=seeds)
    return results

def load_run(ctx, path, data, device):
    meta = read_json(Path(path) / "run.json")
    if meta["fingerprints"]["code_content_sha256"] != code_digest(ctx.root):
        raise ValueError("The training code changed after this model was trained (src/bdsl training files). "
                         "Restore the original code (see the run's source.zip) or retrain.")
    current = ctx.fingerprints()
    for key, value in current.items():
        if meta["fingerprints"].get(key) != value:
            raise ValueError(f"Run/data contract mismatch: {key}")
    model = make_model(meta["model"], data, meta["config"]).to(device)
    ck = torch.load(Path(path) / "best.pt", map_location=device, weights_only=True)
    if ck["fingerprints"] != meta["fingerprints"]:
        raise ValueError("Checkpoint/run identity mismatch")
    model.load_state_dict(ck["model"]); model.eval()
    return model, meta

def benchmark(ctx):
    data = Data(ctx)
    rows = sorted(data.rows(ctx.args.split), key=lambda r: int(r["frames"]))
    selected = [rows[i] for i in sorted({0, len(rows) // 2, len(rows) - 1})]
    device, note = resolve_device(ctx.args.device)
    results = []
    for name in ctx.args.models:
        model = make_model(name, data, ctx.config).to(device)
        for row in selected:
            if device.type == "cuda": torch.cuda.synchronize(); torch.cuda.reset_peak_memory_stats()
            started = time.perf_counter()
            tokens, lengths, target, mask = data.motion_batch([row], device)
            out, log_len, extra = model.training_output(tokens, lengths, target)
            loss, _ = masked_loss(out, target, mask, lengths, log_len, value_weights(2).to(device), .5, .1)
            loss.backward()
            prediction = predict_motion(model, data, row, device)
            if device.type == "cuda": torch.cuda.synchronize()
            results.append({"model": name, "index": row["index"], "target_frames": len(target[0]),
                            "predicted_frames": len(prediction["z"]), "seconds": time.perf_counter() - started,
                            "peak_cuda_bytes": torch.cuda.max_memory_allocated() if device.type == "cuda" else None})
    result = {"device": device_info(device), "device_note": note, "measurements": results,
              "forecast": "Random-initialization timing is not learned-duration timing; remeasure representative trained lengths.",
              "quality_results": "NOT_RUN"}
    save_json(ctx.path("reports/BENCHMARK.json"), result)
    ctx.record("P05_benchmark", "PASS", **result)
    return result
