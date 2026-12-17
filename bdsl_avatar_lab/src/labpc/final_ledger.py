"""A second record of the one-time final test, kept OUTSIDE bdsl_avatar_lab and outside the workspace.

The study allows the test set to be used ONCE in total. bdsl.full.protocol already records the
attempt inside the workspace (workspace/final_attempts/). That record disappears from view if bdsl_avatar_lab
is copied again into a new folder or a new workspace is started. This file adds a second record in
the user's home folder (~/.local/share/bdsl_lab_pc/final_test_attempts/), so a second final test is
refused on this PC even then. It only adds a check: it never resets, moves or deletes a record.

Tests point it at a temporary folder with the environment variable BDSL_FINAL_LEDGER_DIR.
"""
from __future__ import annotations

import getpass
import json
import os
import platform
import time
from pathlib import Path

ENV = "BDSL_FINAL_LEDGER_DIR"


def ledger_dir() -> Path:
    if os.environ.get(ENV):
        return Path(os.environ[ENV]).expanduser()
    base = os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")
    return Path(base) / "bdsl_lab_pc" / "final_test_attempts"


def attempts() -> list[dict]:
    """Every final-test attempt recorded on this PC (for this user), oldest first."""
    folder = ledger_dir()
    if not folder.is_dir():
        return []
    out = []
    for p in sorted(folder.glob("*.json")):
        try:
            out.append(json.loads(p.read_text(encoding="utf-8")) | {"_file": str(p)})
        except (OSError, ValueError):
            out.append({"attempt_id": p.stem, "_file": str(p), "note": "unreadable record (still counts)"})
    return sorted(out, key=lambda a: a.get("created_utc", ""))


def workspace_attempts(ws: Path) -> list[Path]:
    folder = Path(ws) / "final_attempts"
    return sorted(folder.glob("*.json")) if folder.is_dir() else []


def refuse_if_used(ws: Path) -> None:
    """Stop before the confirmation question if the test set was already used here or on this PC."""
    local = workspace_attempts(ws)
    if local:
        raise RuntimeError(f"The test set was already used for this workspace (record: {local[0]}). The study allows "
                           "ONE final test in total; it cannot be repeated. Its results are in "
                           f"{Path(ws) / 'reports/FINAL_TEST_SUMMARY.md'}.")
    previous = attempts()
    if previous:
        a = previous[0]
        raise RuntimeError("The test set was already used on this PC "
                           f"(attempt {a.get('attempt_id', '?')}, {a.get('created_utc', 'time unknown')}, "
                           f"workspace {a.get('workspace', 'unknown')}). The study allows ONE final test in total, so it "
                           "cannot be repeated, also not in a new workspace or a new copy of bdsl_avatar_lab. The results are in "
                           f"that workspace (reports/FINAL_TEST_SUMMARY.md). Record: {a['_file']}")


def record(ticket: dict, ws: Path) -> Path:
    """Write the PC-level record of a consumed attempt (never overwrites an existing record)."""
    folder = ledger_dir()
    folder.mkdir(parents=True, exist_ok=True)
    try:
        user = getpass.getuser()
    except Exception:  # noqa: BLE001 - informational only
        user = "unknown"
    entry = {"schema": "labpc-final-attempt-v1", "attempt_id": ticket["attempt_id"],
             "created_utc": ticket.get("created_utc") or time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime()),
             "workspace": str(Path(ws).resolve()), "freeze_hash": ticket.get("freeze_hash"),
             "fingerprints": ticket.get("fingerprints"), "host": platform.node(), "user": user,
             "rule": "One final test in total. Keep this file; never delete it."}
    path = folder / f"{ticket['attempt_id']}.json"
    with path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(entry, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    return path
