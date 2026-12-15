"""Small shared helpers for the Lab PC tools."""
from __future__ import annotations

import json
import os
import sys
import time
from argparse import Namespace
from contextlib import contextmanager
from pathlib import Path

from bdsl.paths import find_project_root
from bdsl.settings import load_settings


def root() -> Path:
    return find_project_root()


def settings(lab_config=None) -> dict:
    return load_settings(root(), lab_config)


def workspace(s: dict, override=None) -> Path:
    return Path(override).resolve() if override else Path(s["workspace_dir"])


def study_args(work_dir=None, lab_config=None, device="auto", **extra) -> Namespace:
    """The argument object the bdsl.full steps expect, with safe defaults."""
    base = dict(project_root=None, lab_config=lab_config, work_dir=work_dir, input_dir=None, config=None,
                device=device, video_root=None, refresh_hashes=False, model_file=None, workers=None,
                benchmark=False, seeds=None, resume="auto", session_seconds=None, max_steps=None, overfit=0,
                split="val", confirm_final=False, ticket=None, query=None, pool=None, source=None, paired=None)
    base.update(extra)
    return Namespace(**base)


def context(**kwargs):
    from bdsl.full.common import Context
    return Context(study_args(**kwargs))


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def say(message: str) -> None:
    print(message, flush=True)


@contextmanager
def workspace_lock(ws: Path, name: str):
    """One preparation/training job per workspace at a time (prevents two jobs writing the same files)."""
    ws.mkdir(parents=True, exist_ok=True)
    lock = ws / f".{name}.lock"
    if lock.exists():
        try:
            info = json.loads(lock.read_text(encoding="utf-8"))
            pid = int(info.get("pid", -1))
        except (OSError, ValueError):
            pid = -1
        if pid > 0 and _alive(pid):
            raise RuntimeError(f"Another '{name}' job (process {pid}) is already running for this workspace. "
                               f"Wait for it, or stop it first (./status.sh shows it). Lock file: {lock}")
        lock.unlink()  # stale lock from a crashed job
    lock.write_text(json.dumps({"pid": os.getpid(), "started": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    try:
        yield
    finally:
        if lock.exists():
            lock.unlink()


@contextmanager
def workspace_locks(ws: Path, names):
    """Several named locks at once (all or none). Training takes one lock per model, so two
    training jobs can share a workspace when they train different models (e.g. one per GPU)."""
    from contextlib import ExitStack
    with ExitStack() as stack:
        for name in names:
            stack.enter_context(workspace_lock(ws, name))
        yield


def _alive(pid: int) -> bool:
    if sys.platform == "win32":
        import ctypes
        handle = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid)
        if handle:
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        return False
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
