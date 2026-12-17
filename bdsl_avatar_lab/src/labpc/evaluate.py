"""Evaluation launcher.

  ./evaluate.sh            validation report (all completed runs; PARTIAL if some are missing)
  ./evaluate.sh --freeze   freeze the study (selected checkpoints, evaluation code, metric config)
  ./evaluate.sh --final    the ONE-TIME test-set evaluation (asks you to type a confirmation)

The test set is opened only by --final, only after --freeze, and only once: the attempt is recorded
in the workspace (workspace/final_attempts/) and in the user's home folder (labpc/final_ledger.py),
so a second final test is refused, also in a new workspace or a new copy of bdsl_avatar_lab.
"""
from __future__ import annotations

import time
from pathlib import Path

from bdsl.full.common import MOTION_MODELS, read_csv, save_json

from .common import context, say, workspace_lock

CONFIRMATION = "USE THE TEST SET ONCE"
KEY_METRICS = (("mpjpe_body_sw", "Body position error (shoulder widths, lower is better)"),
               ("mpjpe_rhand_mm", "Right-hand shape error (mm, lower is better)"),
               ("mpjpe_lhand_mm", "Left-hand shape error (mm, lower is better)"),
               ("duration_error_s", "Duration error (seconds, lower is better)"),
               ("wrist_energy_ratio", "Wrist movement energy vs real (1.0 = same amount of movement)"),
               ("face_blendshape_mae", "Face expression error (lower is better)"))


def run(freeze=False, final=False, yes_final=None, lab_config=None, work_dir=None, device=None):
    ctx = context(lab_config=lab_config, work_dir=work_dir, device=device or "auto")
    if not ctx.source("preprocessing/PREPROCESS.json").exists():
        raise RuntimeError("The dataset is not prepared. Run ./prepare_dataset.sh first.")
    with workspace_lock(ctx.out, "evaluate"):
        if final:
            return run_final(ctx, lab_config, work_dir, device, yes_final)
        if freeze:
            from bdsl.full import protocol
            record = protocol.freeze(ctx)
            say(f"Study frozen: {ctx.path('state/FROZEN_STUDY.json')} (hash {record['freeze_hash'][:16]})")
            return {"status": "FROZEN", "freeze_hash": record["freeze_hash"]}
        return run_validation(ctx)


def run_validation(ctx):
    from bdsl.full import evaluation
    runs = evaluation.choose_runs(ctx, require_all=False)
    expected = [f"{m}:{s}" for m in ("model_a", *MOTION_MODELS) for s in ctx.config["seeds"]]
    missing = [k for k in expected if k not in runs]
    complete = not missing
    say(f"Completed runs: {len(runs)} of {len(expected)}" + (f"; missing {missing}" if missing else ""))
    t0 = time.perf_counter()
    if complete:
        evaluation.validate_study(ctx)
    else:
        say("PARTIAL validation report: only the completed runs and the baselines are evaluated. "
            "A study freeze needs all runs.")
        evaluation.evaluate_text_runs(ctx, "val", frozen={"runs": runs})
        evaluation.evaluate_motion_runs(ctx, "val", frozen={"runs": runs})
        evaluation.comparison(ctx, "val")
    path = write_summary(ctx, "val", partial=not complete, missing=missing)
    say(f"Validation report written in {(time.perf_counter() - t0) / 60:.1f} min: {path}")
    return {"status": "COMPLETE" if complete else "PARTIAL", "summary": str(path), "missing_runs": missing}


def run_final(ctx, lab_config, work_dir, device, yes_final):
    from bdsl.full import protocol
    from . import final_ledger
    if ctx.subset is not None:
        raise RuntimeError("An engineering subset workspace never uses the test set.")
    if not ctx.source("state/FROZEN_STUDY.json").exists():
        raise RuntimeError("Freeze the study first: ./evaluate.sh --freeze")
    protocol.checked_freeze(ctx)
    final_ledger.refuse_if_used(ctx.out)
    say("\nThis evaluates the held-out TEST set. It can be done ONCE in total (also not again in another")
    say("workspace or copy of bdsl_avatar_lab) and the result cannot be repeated or tuned afterwards.")
    say("Do it only when the study is final.")
    answer = yes_final if yes_final is not None else input(f'Type "{CONFIRMATION}" to continue: ')
    if answer.strip() != CONFIRMATION:
        say("Not confirmed. Nothing was done.")
        return {"status": "CANCELLED"}
    final_ctx = context(lab_config=lab_config, work_dir=work_dir, device=device or "auto", confirm_final=True)
    ticket = protocol.mark_attempt(final_ctx)
    say(f"Final attempt recorded in the workspace: {ticket['attempt_id']}")
    try:
        say(f"Final attempt recorded for this PC: {final_ledger.record(ticket, ctx.out)}")
    except OSError as exc:   # the attempt is already consumed in the workspace ledger; never waste it
        say(f"WARNING: the home-folder record could not be written ({exc}). The workspace record "
            f"({ctx.out / 'final_attempts'}) still counts. Keep it.")
    state = protocol.evaluate_final(final_ctx)
    path = write_summary(final_ctx, "test", partial=False, missing=[])
    say(f"Final test evaluation {state['state']}: {path}")
    return {"status": state["state"], "summary": str(path)}


def _read(path):
    import json
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}


def _fmt(row):
    if not row or row.get("estimate") in (None, ""):
        return "n/a"
    return f"{float(row['estimate']):.3f} [{float(row['low']):.3f}, {float(row['high']):.3f}]"


def write_summary(ctx, split, partial, missing):
    folder = ctx.path(f"eval/{split}")
    comparison = read_csv(folder / "comparison.csv") if (folder / "comparison.csv").exists() else []
    text = read_csv(folder / "text_by_type.csv") if (folder / "text_by_type.csv").exists() else []
    models = sorted({r["model"] for r in comparison}, key=lambda m: (m not in ("B0", "B1"), m))
    lookup = {(r["model"], r["metric"]): r for r in comparison}
    L = [f"# {'Validation' if split == 'val' else 'FINAL TEST'} summary", "",
         f"Workspace `{ctx.out}`, written {time.strftime('%Y-%m-%d %H:%M:%S')}.", ""]
    if split == "test":
        ticket = ctx.source("state/FINAL_ATTEMPT_TICKET.json")
        ticket = _read(ticket) if ticket.exists() else {}
        L += ["> **The one-time final test of the study** (official full-study result on the Lab PC). "
              f"Attempt `{ticket.get('attempt_id', '?')}` at {ticket.get('created_utc', '?')}, "
              f"study freeze `{str(ticket.get('freeze_hash', '?'))[:16]}`. It cannot be repeated or tuned.", ""]
    else:
        L += ["> Validation set only. Used to choose and compare models; the test set is not used here.", ""]
    if ctx.subset is not None:
        L += ["> **ENGINEERING SUBSET**: tiny data and few epochs. These numbers mean nothing about the method.", ""]
    if partial:
        L += [f"> **PARTIAL**: missing runs {missing}. Numbers cover only completed runs.", ""]
    L += ["## Motion (values averaged over seeds; 95% block-bootstrap interval in brackets)", "",
          "Model names: `_oracle` = motion model given the true gloss; `_e2e` = given Model A's predicted gloss "
          "(the real app path). B0 = mean motion baseline, B1 = retrieval baseline.", "",
          "| Metric | " + " | ".join(models) + " |", "|---|" + "---|" * len(models)]
    for key, label in KEY_METRICS:
        L.append(f"| {label} | " + " | ".join(_fmt(lookup.get((m, key))) for m in models) + " |")
    if text:
        L += ["", "## Model A (Bangla -> gloss), unique normalized glosses", "",
              "| Model | Seed | Subset | WER (lower better) | BLEU-4 | chrF |", "|---|---|---|---|---|---|"]
        for r in text:
            if r["unit"] == "unique normalized gloss" and r["subset"] in ("overall", "expanded", "same_as_gloss"):
                cells = [f"{float(r[k]):.3f}" if r.get(k) not in (None, "") else "n/a" for k in ("wer", "bleu4", "chrf")]
                L.append(f"| {r['model']} | {r['seed'] or '-'} | {r['subset']} | " + " | ".join(cells) + " |")
        L += ["", "`copy` copies the Bangla input as the gloss. Because about 59% of inputs are exact copies of the "
              "gloss (`same_as_gloss`), Model A must be compared with `copy` and per sentence type."]
    L += ["", "## How to read this (limits of automatic evaluation)", "",
          "- These numbers compare generated landmarks with MediaPipe landmarks of real recordings.",
          "- They cannot show that the signing is correct BdSL, understandable to Deaf signers, or natural.",
          "- A model can score well while moving too little: check `wrist_energy_ratio` (near 1.0 is good) "
          "and watch the outputs in the app.",
          "- Bangla inputs are synthetic; Model A scores say nothing about real, freely written Bangla.",
          "- Human evaluation was not performed.", "",
          f"Full tables: `{folder}` (comparison.csv, paired_differences.csv, motion_per_item.csv, figures/)."]
    path = ctx.path(f"reports/{'VALIDATION' if split == 'val' else 'FINAL_TEST'}_SUMMARY.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    save_json(ctx.path(f"reports/{'VALIDATION' if split == 'val' else 'FINAL_TEST'}_SUMMARY.json"),
              {"partial": partial, "missing": missing, "models": models})
    return path
