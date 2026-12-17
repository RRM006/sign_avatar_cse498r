"""Training launcher: Model A (Bangla -> gloss) and the three motion families, three seeds each.

Modes
  full (default)  the study: every model x seed, resumable; a crashed or stopped run continues
                  from its last checkpoint when you start ./train.sh again
  --check         a 2-minute engineering check of the GPU path (tiny overfit runs in a separate
                  folder; never results): forward/backward, checkpoint save, resume, load
  --quick         only for an engineering subset workspace: 3 epochs per run, to test the app
"""
from __future__ import annotations

import copy
import time
from pathlib import Path

import yaml

from bdsl.full.common import read_json, save_json

from .common import context, say, workspace_locks

MOTION = ("model_b", "attn_bigru", "progressive")


def _require_prepared(ctx):
    if not ctx.source("preprocessing/PREPROCESS.json").exists():
        raise RuntimeError(f"The dataset is not prepared in {ctx.out}. Run ./prepare_dataset.sh first.")


def _device_guard(ctx, device, allow_cpu):
    import torch
    if device == "cpu" or torch.cuda.is_available():
        return
    if not allow_cpu:
        raise RuntimeError("PyTorch cannot see a CUDA GPU. Training the motion models on the CPU would take days. "
                           "Run ./verify.sh --env to see why, or add --allow-cpu if you really want CPU training.")


def _summary(ctx, models, seeds):
    rows = []
    for name in models:
        for seed in seeds:
            runs = sorted(ctx.path(f"runs/{name}/seed{seed}").glob("*/run.json"))
            if not runs:
                rows.append({"model": name, "seed": seed, "status": "not started"})
                continue
            meta = read_json(runs[-1])
            curves = runs[-1].parent / "curves.csv"
            epochs = max(0, sum(1 for _ in curves.open(encoding="utf-8")) - 1) if curves.exists() else 0
            rows.append({"model": name, "seed": seed, "status": meta["status"], "epochs": epochs,
                         "best_validation": meta.get("best_validation"), "minutes": round(meta.get("seconds", 0) / 60, 1),
                         "run": runs[-1].parent.name})
    return rows


def run(models=None, seeds=None, fresh=False, quick=False, check=False, allow_cpu=False,
        lab_config=None, work_dir=None, device=None):
    ctx = context(lab_config=lab_config, work_dir=work_dir)
    device = device or ctx.settings["hardware"]["device"]
    models = list(models or ctx.settings["training"]["models"])
    seeds = list(seeds or ctx.settings["training"]["seeds"])
    _require_prepared(ctx)
    _device_guard(ctx, device, allow_cpu)
    if check:
        return engineering_check(ctx, lab_config, device)
    config_path = None
    if quick:
        if ctx.subset is None:
            raise RuntimeError("--quick is only for an engineering subset workspace (prepare_dataset.sh --subset N)")
        config = copy.deepcopy(yaml.safe_load((ctx.root / "config/study.yaml").read_text(encoding="utf-8")))
        config.update(epochs=3, patience=3)
        config_path = ctx.out / "QUICK_STUDY.yaml"
        config_path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8", newline="\n")
        say("QUICK engineering training: 3 epochs per run on the subset. These models are for testing the app only.")
    hours = ctx.settings["training"]["session_hours"]
    from bdsl.full import training
    started = time.perf_counter()
    # One lock per model: a second job may train OTHER models at the same time (for example on the
    # second GPU, ./train.sh --gpu 0 --models ...); the same model is never trained twice at once.
    with workspace_locks(ctx.out, [f"train_{name}" for name in models]):
        for name in models:
            local = context(lab_config=lab_config, work_dir=ctx.out, device=device, config=config_path,
                            seeds=seeds, resume="new" if fresh else "auto",
                            session_seconds=int(hours * 3600) if hours else 0)
            say(f"\n=== {name}: seeds {seeds} ===")
            results = training.train(local, name)
            if any(r["status"] != "completed" for r in results) or len(results) != len(seeds):
                say(f"{name} did not finish all seeds (status: {[r['status'] for r in results]}). "
                    "Run ./train.sh again to continue from the last checkpoint.")
                break
    # The status file covers every configured model and seed (also those another job trains).
    all_models = list(dict.fromkeys([*ctx.settings["training"]["models"], *models]))
    all_seeds = list(dict.fromkeys([*ctx.settings["training"]["seeds"], *seeds]))
    rows = _summary(ctx, all_models, all_seeds)
    save_json(ctx.path("reports/TRAINING_STATUS.json"), {"rows": rows, "updated": time.strftime("%Y-%m-%d %H:%M:%S")})
    say(f"\nTraining call finished after {(time.perf_counter() - started) / 3600:.2f} h")
    for r in rows:
        say(f"  {r['model']:<12} seed {r['seed']}: {r['status']:<12} epochs {r.get('epochs', '-'):<4} "
            f"best validation {r.get('best_validation', '-')}" + ("" if r["model"] in models and r["seed"] in seeds else "   (not part of this job)"))
    done = all(r["status"] == "completed" for r in rows if r["model"] in models and r["seed"] in seeds)
    return {"status": "COMPLETE" if done else "INCOMPLETE", "rows": rows}


def engineering_check(ctx, lab_config, device):
    """Tiny overfit runs (8 clips, a few steps) in <workspace>/engineering_check. Not results."""
    import torch
    from bdsl.full import training
    from bdsl.full.dataset import Data
    out = ctx.out / "engineering_check"
    report = {"purpose": "engineering check only; these runs are never used as results", "models": {}}
    for name in ("model_a", *MOTION):
        t0 = time.perf_counter()
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats()
        first = context(lab_config=lab_config, work_dir=out, input_dir=ctx.out, device=device, seeds=[42],
                        resume="new", overfit=8, max_steps=3)
        r1 = training.train_seed(first, name, 42, float("inf"), "new")
        second = context(lab_config=lab_config, work_dir=out, input_dir=ctx.out, device=device, seeds=[42],
                         resume=r1["run_dir"], overfit=8, max_steps=6)
        r2 = training.train_seed(second, name, 42, float("inf"), r1["run_dir"])
        meta = read_json(Path(r2["run_dir"]) / "run.json")
        model, _ = training.load_run(second, r2["run_dir"], Data(second), training.resolve_device(device)[0])
        report["models"][name] = {"first_call": r1["status"], "resumed_call": r2["status"],
                                  "steps_after_resume": torch.load(Path(r2["run_dir"]) / "last.pt", map_location="cpu",
                                                                    weights_only=True)["state"]["steps"],
                                  "best_checkpoint_loaded": True, "parameters": meta["parameters"],
                                  "device": meta["device"]["device"], "seconds": round(time.perf_counter() - t0, 1),
                                  "peak_gpu_mib": round(torch.cuda.max_memory_allocated() / 2 ** 20)
                                  if torch.cuda.is_available() else None}
        say(f"  {name}: {report['models'][name]}")
    ok = all(m["steps_after_resume"] == 6 for m in report["models"].values())
    report["status"] = "PASS" if ok else "FAIL"
    save_json(ctx.path("reports/ENGINEERING_CHECK.json"), report)
    say(f"Engineering check: {report['status']} (saved to {ctx.path('reports/ENGINEERING_CHECK.json')})")
    return report
