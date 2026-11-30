"""Per-seed registry updates, preserving legacy/report rows and unknown columns."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from ..provenance import append_registry

FULL_COLUMNS = ("run_id", "model", "seed", "config_hash", "data_hash", "split_hash", "feature_hash",
                "annotation_hash", "git_commit", "dirty", "code_snapshot_sha256", "code_content_sha256",
                "metrics", "status", "started_utc", "finished_utc", "notes")
HASH_FIELDS = ("config_hash", "data_hash", "split_hash", "feature_hash", "annotation_hash",
               "code_content_sha256")
STATES = {
    "planned": {"planned", "running", "failed"},
    "running": {"running", "interrupted", "completed", "failed"},
    "interrupted": {"interrupted", "running", "failed"},
    "failed": {"failed", "running"},
    "completed": {"completed"},
}


def upsert_seed_run(path: Path, row: dict) -> Path:
    """Single-writer atomic replacement. Concurrent workers must merge separate registries later.

    Full rows use (run_id, model, seed). No legacy multi-seed record is expanded or relabelled.
    Existing snapshot and data/config fingerprints must match when resuming a run.
    """
    row = dict(row)
    for field in ("run_id", "model", "seed", "status"):
        if field not in row or str(row[field]).strip() == "":
            raise ValueError(f"Missing registry field: {field}")
    if isinstance(row["seed"], bool) or not re.fullmatch(r"-?\d+", str(row["seed"])):
        raise ValueError("Registry seed must be one integer, not a seed list")
    row["seed"] = str(int(row["seed"]))
    if row["status"] not in STATES:
        raise ValueError(f"Unsupported run status: {row['status']}")
    rows = []
    if Path(path).exists():
        with Path(path).open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    matches = [r for r in rows if all(str(r.get(k, "")) == str(row[k]) for k in ("run_id", "model", "seed"))]
    if len(matches) > 1:
        raise ValueError("Duplicate per-seed keys in registry; reconcile before updating")
    old = matches[0] if matches else {}
    if old:
        if row["status"] not in STATES.get(old["status"], set()):
            raise ValueError(f"Illegal status transition: {old['status']} -> {row['status']}")
        for field in (*HASH_FIELDS, "code_snapshot_sha256"):
            if old.get(field) and row.get(field) and str(old[field]).lower() != str(row[field]).lower():
                raise ValueError(f"Resume fingerprint changed: {field}; use a new run ID")
    merged = {**old, **row}
    for field in (*HASH_FIELDS, "code_snapshot_sha256"):
        value = "" if merged.get(field) is None else str(merged.get(field, ""))
        required = merged["status"] in ("running", "interrupted", "completed")
        if (required or value) and not re.fullmatch(r"[0-9a-fA-F]{64}", value):
            raise ValueError(f"Missing or invalid SHA-256: {field}")
        merged[field] = value.lower()
    if isinstance(merged.get("metrics"), dict):
        merged["metrics"] = json.dumps(merged["metrics"], ensure_ascii=False, sort_keys=True, allow_nan=False)
    for field in FULL_COLUMNS:
        merged.setdefault(field, "")
    return append_registry(path, merged, key_fields=("run_id", "model", "seed"))
