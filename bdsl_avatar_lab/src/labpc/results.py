"""The 'Study results' view of the app: training runs, the validation report and (only after the
one-time final test) the final test results, read from the workspace files. Nothing is computed or
re-scored here; the numbers are exactly those of reports/ and eval/ written by ./evaluate.sh."""
from __future__ import annotations

import re
import time
from pathlib import Path

from bdsl.full.common import read_csv

from .common import read_json

MOTION_METRICS = (("mpjpe_body_sw", "Body position error", "shoulder widths", "lower"),
                  ("dtw_body_sw", "Body error, timing-tolerant (DTW)", "shoulder widths", "lower"),
                  ("mpjpe_rhand_mm", "Right-hand shape error", "mm", "lower"),
                  ("mpjpe_lhand_mm", "Left-hand shape error", "mm", "lower"),
                  ("duration_error_s", "Duration error", "seconds", "lower"),
                  ("velocity_body_ratio", "Body speed vs real", "1.0 = same", "near 1"),
                  ("wrist_energy_ratio", "Wrist movement energy vs real", "1.0 = same", "near 1"),
                  ("face_blendshape_mae", "Face expression error", "", "lower"))
MODEL_ORDER = ("B0", "B1", "model_b_oracle", "attn_bigru_oracle", "progressive_oracle",
               "model_b_e2e", "attn_bigru_e2e", "progressive_e2e")
MODEL_LABELS = {"B0": "B0 average motion (baseline)", "B1": "B1 most similar training clip (baseline)",
                "model_b_oracle": "Model B, true gloss", "attn_bigru_oracle": "Attention BiGRU, true gloss",
                "progressive_oracle": "Progressive Transformer, true gloss",
                "model_b_e2e": "Model B, Model A's gloss", "attn_bigru_e2e": "Attention BiGRU, Model A's gloss",
                "progressive_e2e": "Progressive Transformer, Model A's gloss"}
FIGURE = re.compile(r"[A-Za-z0-9_.+\-]+\.png")      # learning-curve names contain "+0000" (run time stamps)


def _num(value):
    try:
        return None if value in (None, "") else float(value)
    except ValueError:
        return None


def _when(path: Path):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(path.stat().st_mtime)) if path.exists() else None


def final_complete(ws: Path) -> bool:
    p = ws / "state/FINAL_TEST_STATE.json"
    return p.exists() and read_json(p).get("state") == "COMPLETE"


def training_rows(ctx) -> list[dict]:
    rows = []
    for model in ctx.settings["training"]["models"]:
        for seed in ctx.config["seeds"]:
            runs = sorted(ctx.source(f"runs/{model}/seed{seed}").glob("*/run.json"))
            if not runs:
                rows.append({"model": model, "seed": seed, "status": "not started"})
                continue
            meta = read_json(runs[-1])
            curves = runs[-1].parent / "curves.csv"
            values = [_num(r.get("validation_score")) for r in read_csv(curves)] if curves.exists() else []
            values = [v for v in values if v is not None]
            rows.append({"model": model, "seed": seed, "status": meta.get("status"), "epochs": len(values),
                         "best_validation": meta.get("best_validation") if meta.get("best_validation") is not None
                         else (min(values) if values else None), "run": runs[-1].parent.name})
    return rows


def split_results(ws: Path, split: str) -> dict:
    """Validation ('val') or final test ('test') results, exactly as written by ./evaluate.sh."""
    name = "VALIDATION" if split == "val" else "FINAL_TEST"
    summary_md = ws / f"reports/{name}_SUMMARY.md"
    folder = ws / f"eval/{split}"
    if split == "test" and not final_complete(ws):
        return {"available": False, "reason": "The final test has not been run. It is a one-time step after the study "
                                              "freeze: ./evaluate.sh --freeze, then ./evaluate.sh --final."}
    if not (folder / "comparison.csv").exists():
        return {"available": False, "reason": "No validation report yet. It is written at the end of bash run_all.sh "
                                              "(or by ./evaluate.sh)."}
    meta = read_json(ws / f"reports/{name}_SUMMARY.json") if (ws / f"reports/{name}_SUMMARY.json").exists() else {}
    table = {(r["model"], r["metric"]): r for r in read_csv(folder / "comparison.csv")}
    models = [m for m in MODEL_ORDER if any(k[0] == m for k in table)]
    models += sorted({k[0] for k in table} - set(models))
    motion = []
    for key, label, unit, better in MOTION_METRICS:
        cells = {}
        for m in models:
            r = table.get((m, key))
            if r and _num(r.get("estimate")) is not None:
                cells[m] = {"estimate": _num(r["estimate"]), "low": _num(r.get("low")), "high": _num(r.get("high")),
                            "seed_sd": _num(r.get("seed_sd"))}
        motion.append({"metric": key, "label": label, "unit": unit, "better": better, "values": cells})
    text = []
    if (folder / "text_by_type.csv").exists():
        for r in read_csv(folder / "text_by_type.csv"):
            if r.get("unit") == "unique normalized gloss" and r.get("subset") in ("overall", "expanded", "same_as_gloss"):
                text.append({"model": r["model"], "seed": r.get("seed") or "", "subset": r["subset"],
                             "wer": _num(r.get("wer")), "bleu4": _num(r.get("bleu4")), "chrf": _num(r.get("chrf"))})
    figures = sorted(p.name for p in (folder / "figures").glob("*.png")) if (folder / "figures").is_dir() else []
    return {"available": True, "split": split, "written": _when(summary_md), "partial": bool(meta.get("partial")),
            "missing_runs": meta.get("missing", []), "models": [{"key": m, "label": MODEL_LABELS.get(m, m)} for m in models],
            "motion": motion, "text": text, "figures": figures,
            "summary_file": str(summary_md) if summary_md.exists() else None}


def collect(ctx) -> dict:
    ws = ctx.out
    kind = ws / "WORKSPACE_KIND.json"
    frozen = ws / "state/FROZEN_STUDY.json"
    ticket = ws / "state/FINAL_ATTEMPT_TICKET.json"
    state = ws / "state/FINAL_TEST_STATE.json"
    from . import final_ledger
    pc_attempts = [{k: a.get(k) for k in ("attempt_id", "created_utc", "workspace")} for a in final_ledger.attempts()]
    return {"workspace": str(ws),
            "workspace_kind": read_json(kind)["kind"] if kind.exists() else "study",
            "training": training_rows(ctx),
            "validation": split_results(ws, "val"),
            "final_test": split_results(ws, "test"),
            "freeze": {"done": frozen.exists(), "at": read_json(frozen).get("created_utc") if frozen.exists() else None},
            "final_attempt": {"ticket": read_json(ticket) if ticket.exists() else None,
                              "state": read_json(state).get("state") if state.exists() else "not run",
                              "this_pc": pc_attempts}}


def figure_path(ws: Path, split: str, name: str):
    """A figure file that may be shown in the app; None for anything else (or test figures before the final test)."""
    if split not in ("val", "test") or not FIGURE.fullmatch(name) or (split == "test" and not final_complete(ws)):
        return None
    p = (ws / f"eval/{split}/figures/{name}").resolve()
    base = (ws / f"eval/{split}/figures").resolve()
    return p if p.is_file() and p.is_relative_to(base) else None
