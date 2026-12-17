"""./export_results.sh: copy the results and the evidence of the study into ONE folder that you can
keep, back up or hand in: workspace/exports/results_<date>_<time>/.

It copies (never moves) the reports, the evaluation tables and figures, the trained checkpoints
(best.pt) with their run records and learning curves, the data-freeze and split records, the study
freeze and final-test records (including the home-folder record of the final test), the settings,
the installed package list and the logs. It never copies the raw videos or the MediaPipe feature
files. Every copied file is listed with its SHA-256 in SHA256SUMS.txt, so the copy can be checked
later with:  sha256sum --quiet -c SHA256SUMS.txt
"""
from __future__ import annotations

import hashlib
import json
import shutil
import time
from pathlib import Path

from .common import context, say

DATA_FILES = ("DATA_FREEZE.json", "SPLIT_REPORT.json", "SPLIT_POLICY_REPORT.json", "DATASET_DISCOVERY.json",
              "PAIR_PROVENANCE.json", "REFERENCE_VIDEO_COMPARISON.json", "split.csv", "features.csv")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _copy(src: Path, dest: Path, copied: list) -> None:
    if src.is_file():
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        copied.append(dest)


def _copy_tree(src: Path, dest: Path, copied: list, skip_suffixes=(".npz",)) -> None:
    if not src.is_dir():
        return
    for p in sorted(src.rglob("*")):
        if p.is_file() and p.suffix not in skip_suffixes and not p.name.endswith(".lock"):
            _copy(p, dest / p.relative_to(src), copied)


def run(lab_config=None, work_dir=None, with_last=False) -> dict:
    ctx = context(lab_config=lab_config, work_dir=work_dir)
    ws = ctx.out
    if not ws.is_dir():
        raise RuntimeError(f"The workspace {ws} does not exist yet: nothing to export.")
    stamp = time.strftime("%Y%m%d_%H%M%S")
    dest = ws / "exports" / f"results_{stamp}"
    n = 1
    while dest.exists():                     # two exports in the same second: never overwrite one
        n += 1
        dest = ws / "exports" / f"results_{stamp}_{n}"
    dest.mkdir(parents=True)
    copied: list[Path] = []
    say(f"Exporting results and evidence to {dest} ...")

    _copy_tree(ws / "reports", dest / "reports", copied)
    for split in ("val", "test"):                      # tables and figures; predicted-motion .npz files are skipped
        _copy_tree(ws / f"eval/{split}", dest / f"eval/{split}", copied)
    _copy_tree(ws / "state", dest / "state", copied)
    _copy_tree(ws / "final_attempts", dest / "final_attempts/workspace_record", copied)
    from . import final_ledger
    for a in final_ledger.attempts():
        _copy(Path(a["_file"]), dest / "final_attempts/this_pc_record" / Path(a["_file"]).name, copied)
    _copy_tree(ws / "review", dest / "review", copied)
    _copy_tree(ws / "preprocessing", dest / "preprocessing", copied)
    _copy_tree(ws / "inputs", dest / "inputs", copied)          # Model A input sentences and split inputs
    for name in DATA_FILES:
        _copy(ws / "data" / name, dest / "data" / name, copied)
    runs = []
    for run_json in sorted((ws / "runs").glob("*/seed*/*/run.json")):
        folder = run_json.parent
        rel = folder.relative_to(ws)
        meta = json.loads(run_json.read_text(encoding="utf-8"))
        wanted = ["run.json", "curves.csv", "best.pt"] + (["last.pt"] if with_last else [])
        for name in wanted:
            _copy(folder / name, dest / rel / name, copied)
        for log in folder.glob("*.log"):
            _copy(log, dest / rel / log.name, copied)
        runs.append({"run": rel.as_posix(), "status": meta.get("status"), "best_checkpoint": (folder / "best.pt").is_file()})
    _copy_tree(ws / "logs", dest / "logs", copied, skip_suffixes=(".pid",))
    for name in ("config/lab_pc.yaml", "config/study.yaml", "config/extraction.yaml", "config/prior_exposure.yaml",
                 "requirements/lab-linux.txt"):
        _copy(ctx.root / name, dest / "settings" / Path(name).name, copied)

    final_state = ws / "state/FINAL_TEST_STATE.json"
    final = json.loads(final_state.read_text(encoding="utf-8")).get("state") if final_state.exists() else "not run"
    validation = (ws / "reports/VALIDATION_SUMMARY.md").exists()
    frozen = (ws / "state/FROZEN_STUDY.json").exists()
    readme = [
        "# Results and evidence export", "",
        f"Made {time.strftime('%Y-%m-%d %H:%M:%S')} from the workspace `{ws}`.", "",
        "| Item | State |", "|---|---|",
        f"| Validation report | {'present: reports/VALIDATION_SUMMARY.md' if validation else 'not written yet'} |",
        f"| Study freeze | {'done: state/FROZEN_STUDY.json' if frozen else 'not done'} |",
        f"| One-time final test | {final}{': reports/FINAL_TEST_SUMMARY.md' if final == 'COMPLETE' else ''} |",
        f"| Training runs | {sum(r['status'] == 'completed' for r in runs)} completed of {len(runs)} run folders |", "",
        "## What is inside", "",
        "- `reports/`: preparation, GPU check, validation and final test summaries, environment check, installed packages.",
        "- `eval/val/`, `eval/test/`: the result tables (CSV/JSON) and figures (predicted-motion files are not copied).",
        "- `runs/<model>/seed<N>/<run>/`: `best.pt` (the trained model the app and the evaluation use), `run.json`, "
        "`curves.csv`" + (", `last.pt`" if with_last else "") + ".",
        "- `state/`: step records, the study freeze, the final-test ticket and state.",
        "- `final_attempts/`: the record of the one-time final test, from the workspace and from this PC's home folder.",
        "- `data/`, `preprocessing/`: the frozen data identity (hashes, split) and the normalization fitted on the training set.",
        "- `settings/`, `logs/`: the settings used and the log of every command.", "",
        "Not inside: the raw videos and the MediaPipe feature files (large; they stay in the workspace).", "",
        "Check this copy later with: `sha256sum --quiet -c SHA256SUMS.txt && echo EXPORT OK`", ""]
    (dest / "README.md").write_text("\n".join(readme), encoding="utf-8", newline="\n")
    lines = [f"{_sha256(p)}  {p.relative_to(dest).as_posix()}" for p in sorted(copied + [dest / "README.md"])]
    (dest / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    size = sum(p.stat().st_size for p in dest.rglob("*") if p.is_file())
    say(f"Exported {len(lines)} files ({size / 2 ** 20:.1f} MiB) to {dest}")
    say("Copy that folder to your USB drive or backup drive, for example:")
    say(f'  cp -r "{dest}" /media/$USER/<drive name>/')
    return {"status": "PASS", "folder": str(dest), "files": len(lines), "mib": round(size / 2 ** 20, 1),
            "final_test": final, "validation_report": validation, "study_freeze": frozen}
