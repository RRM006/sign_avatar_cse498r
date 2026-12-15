"""P10/P11 freeze and an explicit once-only final attempt. Never called by preparation/smoke tests."""
from __future__ import annotations
import json
import os
import uuid
from pathlib import Path
from ..io import sha256_file
from .common import MODELS, SEEDS, digest, read_json, save_json, write_csv, utc
from .evaluation import choose_runs, evaluate_text_runs, evaluate_motion_runs, comparison
from .training import code_digest, load_run
from .dataset import Data
from ..device import resolve_device

def exclusive_json(path, value):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(value, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.flush(); os.fsync(f.fileno())

def freeze(ctx):
    if tuple(ctx.config["seeds"]) != SEEDS:
        raise ValueError("The approved study requires all three seed IDs")
    runs = choose_runs(ctx, require_all=True)
    stage = read_json(ctx.path("state/steps/P10_validation.json"))
    if stage["status"] != "PASS" or stage["runs"] != runs:
        raise ValueError("Current selected runs do not match a completed validation report")
    table = ctx.path("eval/val/comparison.csv")
    if not table.exists():
        raise ValueError("Validation comparison missing")
    device, _ = resolve_device(ctx.args.device)
    data = Data(ctx)
    for run in runs.values():
        path = ctx.source(run["path"])
        if sha256_file(path / "best.pt") != run["checkpoint_sha256"]:
            raise ValueError("Selected checkpoint changed")
        load_run(ctx, path, data, device)
    record = {"schema": "full-study-freeze-v1", "created_utc": utc(), "runs": runs,
              "fingerprints": ctx.fingerprints(), "evaluation_code_hash": code_digest(ctx.root, "evaluation"),
              "training_code_hash": code_digest(ctx.root, "training"),
              "metric_config": ctx.config["bootstrap"], "config": ctx.config,
              "validation_table_sha256": sha256_file(table),
              "protocol": {"test_tuning": False, "human_sample_target": 20, "human_sample_seed": 1729,
                           "qualitative_seed": 42, "human_review_actual": "NOT_PERFORMED",
                           "back_translation": "NOT_RUN: independent validated evaluator unavailable"}}
    record["freeze_hash"] = digest(record)
    target = ctx.path("state/FROZEN_STUDY.json")
    if target.exists():
        old = read_json(target)
        comparable = lambda r: {k: v for k, v in r.items() if k not in ("created_utc", "freeze_hash")}
        if comparable(old) == comparable(record):
            return checked_freeze(ctx)
        raise ValueError("A study freeze already exists; use a new study version, never reset consumed test state")
    exclusive_json(target, record)
    ctx.record("P10_freeze", "PASS", freeze_hash=record["freeze_hash"])
    return record

def checked_freeze(ctx):
    frozen = read_json(ctx.source("state/FROZEN_STUDY.json"))
    if digest({k: v for k, v in frozen.items() if k != "freeze_hash"}) != frozen["freeze_hash"]:
        raise ValueError("Study freeze content was modified")
    if frozen["fingerprints"] != ctx.fingerprints():
        raise ValueError("Frozen data/preprocessing identities differ")
    if frozen["evaluation_code_hash"] != code_digest(ctx.root, "evaluation") or frozen["training_code_hash"] != code_digest(ctx.root, "training"):
        raise ValueError("Training or evaluation source changed after the study freeze")
    for run in frozen["runs"].values():
        p = ctx.source(run["path"])
        if sha256_file(p / "best.pt") != run["checkpoint_sha256"] or sha256_file(p / "run.json") != run["run_sha256"]:
            raise ValueError("Frozen run or checkpoint changed")
    return frozen

def mark_attempt(ctx):
    if not ctx.args.confirm_final:
        raise ValueError("Deliberate --confirm-final invocation required; this consumes the PC attempt")
    if ctx.subset is not None:
        raise ValueError("An engineering subset workspace never uses the final test")
    frozen = checked_freeze(ctx)
    # The Lab PC ledger is the authority for this workspace's single test attempt. Never reset it.
    ledger = ctx.out / "final_attempts" / f"{frozen['fingerprints']['data_hash']}.json"
    ticket = {"schema": "full-final-attempt-v1", "attempt_id": str(uuid.uuid4()), "state": "CONSUMED",
              "created_utc": utc(), "freeze_hash": frozen["freeze_hash"], "fingerprints": frozen["fingerprints"],
              "rule": "One intentional final attempt. Preserve this ledger; no implicit crash retry."}
    exclusive_json(ledger, ticket)
    save_json(ctx.path("state/FINAL_ATTEMPT_TICKET.json"), ticket)
    ctx.record("P11_attempt", "CONSUMED", attempt_id=ticket["attempt_id"], persistent_pc_ledger=ledger.name)
    return ticket

def evaluate_final(ctx):
    if not ctx.args.confirm_final:
        raise ValueError("Final evaluation requires explicit --confirm-final and a PC-issued consumed ticket")
    frozen = checked_freeze(ctx)
    ticket = read_json(ctx.args.ticket or ctx.source("state/FINAL_ATTEMPT_TICKET.json"))
    if ticket["state"] != "CONSUMED" or ticket["freeze_hash"] != frozen["freeze_hash"]:
        raise ValueError("Ticket/freeze mismatch")
    # Complete import/model preflight before opening any final feature/label file.
    import sacrebleu
    import matplotlib
    data = Data(ctx)
    device, _ = resolve_device(ctx.args.device)
    for run in frozen["runs"].values():
        load_run(ctx, ctx.source(run["path"]), data, device)
    marker = ctx.path("state/FINAL_TEST_STATE.json")
    state = {"state": "RUNNING_CONSUMED", "attempt_id": ticket["attempt_id"], "started_utc": utc(),
             "freeze_hash": frozen["freeze_hash"],
             "cross_session_rule": "PC ledger/operator history is authoritative; this cloud file alone is not a global guarantee."}
    exclusive_json(marker, state)
    ctx._final_access = True
    try:
        evaluate_text_runs(ctx, "test", final=True, frozen=frozen)
        evaluate_motion_runs(ctx, "test", final=True, frozen=frozen)
        comparison(ctx, "test")
        _human_forms(ctx, frozen)
        state.update(state="COMPLETE", finished_utc=utc())
        save_json(marker, state)
        ctx.record("P11", "PASS", **state)
        return state
    except Exception as e:
        state.update(state="FAILED_CONSUMED", error=f"{type(e).__name__}: {e}", finished_utc=utc())
        save_json(marker, state)
        ctx.record("P11", "FAILED_CONSUMED", **state)
        raise
    finally:
        ctx._final_access = False

def _human_forms(ctx, frozen):
    rows = ctx.rows("test", final=True, canonical=True)
    rows.sort(key=lambda r: digest([1729, r["index"]]))
    selected = []
    for kind in ("expanded", "same_as_gloss"):
        selected.extend([r for r in rows if r["sentence_type"] == kind][:10])
    seen = {r["index"] for r in selected}
    selected += [r for r in rows if r["index"] not in seen][:max(0, 20 - len(selected))]
    labels = sorted(("model_b", "attn_bigru", "progressive"), key=lambda m: digest([1729, m]))
    mapping = {f"panel_{i+1}": model for i, model in enumerate(labels)}
    forms = [{"index": r["index"], "blind_panel": blind, "seed": 42,
              "reviewer_code": "", "declared_competence": "", "review_date": "",
              "meaning_intelligibility": "", "hand_clarity": "", "source_fidelity": "",
              "notes": "", "status": "NOT_PERFORMED"} for r in selected for blind in mapping]
    write_csv(ctx.path("review/final_blinded_forms.csv"), forms)
    save_json(ctx.path("review/PRIVATE_BLINDING_KEY.json"), mapping)
