"""Find the bdsl_avatar_lab root folder. No machine-specific path is written in code.

The root is the folder whose pyproject.toml names this project ("bdsl-lab-pc"). Search order:
the BDSL_LAB_ROOT environment variable, then upwards from `start`, from this file and from the
current working directory.
"""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_NAME = "bdsl-lab-pc"
_MARKER = "pyproject.toml"


def _is_project_root(path: Path) -> bool:
    marker = path / _MARKER
    if not marker.is_file():
        return False
    return f'name = "{PROJECT_NAME}"' in marker.read_text(encoding="utf-8")


def find_project_root(start: str | os.PathLike | None = None) -> Path:
    explicit = os.environ.get("BDSL_LAB_ROOT")
    if explicit:
        root = Path(explicit).resolve()
        if not _is_project_root(root):
            raise FileNotFoundError(f"BDSL_LAB_ROOT={explicit} has no {PROJECT_NAME} {_MARKER}")
        return root
    starts = [Path(start)] if start else []
    starts += [Path(__file__).resolve().parent, Path.cwd()]
    for s in starts:
        for candidate in [s.resolve(), *s.resolve().parents]:
            if _is_project_root(candidate):
                return candidate
    raise FileNotFoundError(
        f"Could not find the bdsl_avatar_lab folder ({_MARKER} with name {PROJECT_NAME}). "
        "Run the commands from inside bdsl_avatar_lab or set BDSL_LAB_ROOT.")


def ensure_dir(path: str | os.PathLike) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p
