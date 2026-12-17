"""./status.sh: one screen that says where everything stands and what to do next."""
from __future__ import annotations

import json
import time
from pathlib import Path

from bdsl.full.common import read_csv

from .common import _alive, read_json, settings as load_settings

STEP_NAMES = (("P02", "Spreadsheets checked"), ("P03_manifest", "Videos hashed and probed"),
              ("P03_split", "Split assigned"), ("P04_extract", "MediaPipe features"), ("P04_qc", "Quality checks"),
              ("P04_freeze", "Data frozen"), ("P05", "Normalization fitted"))


def _jobs(ws: Path):
    jobs = []
    for lock in ws.glob(".*.lock"):
        try:
            info = json.loads(lock.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if _alive(int(info.get("pid", -1))):
            name = lock.stem.lstrip(".")
            label = f"training {name[len('train_'):]}" if name.startswith("train_") else name
            jobs.append(f"{label} (process {info['pid']}, started {info.get('started')})")
    return jobs


def collect(lab_config=None, work_dir=None) -> dict:
    s = load_settings(lab_config)
    ws = Path(work_dir).resolve() if work_dir else Path(s["workspace_dir"])
    out = {"settings_file": s["_file"], "video_dir": s["dataset"]["video_dir"],
           "video_dir_exists": Path(s["dataset"]["video_dir"]).is_dir(), "workspace": str(ws),
           "running_jobs": _jobs(ws) if ws.exists() else [], "steps": {}, "training": [], "evaluation": {}}
    env = Path(s["workspace_dir"]) / "reports/ENVIRONMENT_CHECK.json"   # the check is per machine, not per workspace
    out["environment"] = read_json(env)["status"] if env.exists() else "not checked yet"
    for key, label in STEP_NAMES:
        p = ws / f"state/steps/{key}.json"
        out["steps"][label] = read_json(p).get("status") if p.exists() else "not done"
    draft = ws / "data/split_draft.csv"
    if draft.exists():
        unique = {r["sha256"] for r in read_csv(draft)}
        done = sum(1 for p in (ws / "features/by_sha").glob("*.npz")) if (ws / "features/by_sha").exists() else 0
        out["features"] = f"{done} of {len(unique)} unique videos"
    for model in s["training"]["models"]:
        for seed in s["training"]["seeds"]:
            runs = sorted((ws / f"runs/{model}/seed{seed}").glob("*/run.json"))
            if not runs:
                out["training"].append({"model": model, "seed": seed, "status": "not started"})
                continue
            meta = read_json(runs[-1])
            curves = runs[-1].parent / "curves.csv"
            rows = read_csv(curves) if curves.exists() else []
            last = time.strftime("%Y-%m-%d %H:%M", time.localtime(curves.stat().st_mtime)) if curves.exists() else "-"
            out["training"].append({"model": model, "seed": seed, "status": meta["status"], "epochs": len(rows),
                                    "best_validation": meta.get("best_validation") or (min(float(r["validation_score"]) for r in rows) if rows else None),
                                    "last_epoch_at": last, "run": runs[-1].parent.name})
    for key, rel in (("validation report", "reports/VALIDATION_SUMMARY.md"), ("study freeze", "state/FROZEN_STUDY.json"),
                     ("final test", "state/FINAL_TEST_STATE.json"), ("engineering check", "reports/ENGINEERING_CHECK.json")):
        p = ws / rel
        out["evaluation"][key] = (read_json(p).get("state") or read_json(p).get("status") or "present") if p.suffix == ".json" and p.exists() \
            else ("present" if p.exists() else "not done")
    from .final_ledger import attempts
    used = attempts()
    out["evaluation"]["final test on this PC"] = (f"USED {used[0].get('created_utc', '')} (workspace {used[0].get('workspace')})"
                                                  if used else "not used")
    exports = sorted((ws / "exports").glob("results_*")) if (ws / "exports").is_dir() else []
    out["evaluation"]["results export"] = exports[-1].name if exports else "not done"
    from .pipeline import progress
    out["run_all"] = progress(lab_config)
    out["next_step"] = next_step(out)
    return out


def next_step(o) -> str:
    running = o.get("run_all", "").startswith(("prepare: RUNNING", "gpu_check: RUNNING", "train: RUNNING",
                                               "evaluate: RUNNING", "running"))
    if running:
        return "Wait: bash run_all.sh is working in the background (bash run_all.sh --status shows progress)"
    if not o["video_dir_exists"] or o["environment"] in ("not checked yet", "FAIL") \
            or o["steps"]["Normalization fitted"] != "PASS" or o["evaluation"]["engineering check"] == "not done" \
            or any(r["status"] != "completed" for r in o["training"]) or o["evaluation"]["validation report"] == "not done":
        return "bash run_all.sh  (continues where it stopped)"
    if o["evaluation"]["study freeze"] == "not done":
        return "Read the validation report; when the study is final: ./evaluate.sh --freeze"
    if o["evaluation"]["final test"] == "not done":
        return "When you are ready to use the test set ONCE: ./evaluate.sh --final"
    if o["evaluation"].get("results export", "not done") == "not done":
        return "Save the results: ./export_results.sh, then ./run_ui.sh to demonstrate."
    return "Everything is done. ./run_ui.sh to demonstrate."


def show(lab_config=None, work_dir=None):
    o = collect(lab_config, work_dir)
    print(f"Settings : {o['settings_file']}")
    print(f"Videos   : {o['video_dir']} ({'found' if o['video_dir_exists'] else 'NOT FOUND'})")
    print(f"Workspace: {o['workspace']}")
    print(f"Environment check: {o['environment']}")
    print(f"One-command run  : {o['run_all']}")
    if o["running_jobs"]:
        print("Running now: " + "; ".join(o["running_jobs"]))
    print("\nDataset preparation:")
    for label, status in o["steps"].items():
        print(f"  {label:<26} {status}")
    if "features" in o:
        print(f"  {'Feature files':<26} {o['features']}")
    print("\nTraining (latest run per model and seed):")
    for r in o["training"]:
        extra = f" epochs {r['epochs']:<4} best validation {r['best_validation']:.4f}  last epoch {r['last_epoch_at']}" \
            if r.get("epochs") and r.get("best_validation") is not None else ""
        print(f"  {r['model']:<12} seed {r['seed']}  {r['status']:<12}{extra}")
    print("\nEvaluation:")
    for k, v in o["evaluation"].items():
        print(f"  {k:<20} {v}")
    print(f"\nNext step: {o['next_step']}")
    return o
