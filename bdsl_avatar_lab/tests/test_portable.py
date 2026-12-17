"""The folder must work after a USB copy to Ubuntu: Linux line endings, valid bash, no Windows
paths in code, documented differences from the main project's code, and intact shipped assets."""
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from conftest import REAL_ROOT

SCRIPTS = sorted([*REAL_ROOT.glob("*.sh"), *(REAL_ROOT / "scripts").glob("*.sh")])
TEXT = [p for p in REAL_ROOT.rglob("*") if p.is_file() and p.suffix in (".py", ".sh", ".yaml", ".js", ".html", ".css", ".md", ".txt", ".toml")
        and not any(part in (".venv", "workspace", "__pycache__", "vendor") or part.startswith("workspace") for part in p.relative_to(REAL_ROOT).parts)]


def test_expected_launchers_exist():
    names = {p.name for p in SCRIPTS}
    assert {"setup.sh", "prepare_dataset.sh", "train.sh", "evaluate.sh", "run_ui.sh", "verify.sh", "status.sh"} <= names


@pytest.mark.parametrize("path", SCRIPTS, ids=lambda p: p.name)
def test_scripts_use_linux_line_endings_and_strict_bash(path):
    data = path.read_bytes()
    assert b"\r" not in data, "Windows line endings break bash on Ubuntu"
    text = data.decode("utf-8")
    assert text.startswith("#!/usr/bin/env bash\n")
    assert "set -euo pipefail" in text


def _bash():
    exe = shutil.which("bash")
    if not exe or "System32" in exe:       # the Windows WSL launcher is not a real bash
        return None
    return exe


@pytest.mark.parametrize("path", SCRIPTS, ids=lambda p: p.name)
def test_scripts_parse_in_bash(path):
    bash = _bash()
    if bash is None:
        pytest.skip("bash not available")
    result = subprocess.run([bash, "-n", str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_text_files_have_no_carriage_returns():
    bad = [str(p.relative_to(REAL_ROOT)) for p in TEXT if b"\r" in p.read_bytes()]
    assert not bad, bad


def test_code_has_no_machine_specific_paths():
    pattern = re.compile(r"[A-Za-z]:[\\/](Users|sign_avatar)|/home/\w+|C:\\\\", re.I)
    code = [p for p in TEXT if p.suffix in (".py", ".sh", ".js", ".yaml") and "tests" not in p.parts]
    bad = [str(p.relative_to(REAL_ROOT)) for p in code if pattern.search(p.read_text(encoding="utf-8"))]
    assert not bad, bad


def _content_sha(path):
    data = path.read_bytes()
    data = data[3:] if data.startswith(b"\xef\xbb\xbf") else data
    return hashlib.sha256(data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")).hexdigest()


def test_every_changed_research_file_is_documented():
    record = json.loads((REAL_ROOT / "src/bdsl/COPIED_FROM_MAIN.json").read_text(encoding="utf-8"))
    changes = (REAL_ROOT / "src/bdsl/CHANGES_FROM_MAIN.md").read_text(encoding="utf-8")
    for rel, original in record["files"].items():
        p = REAL_ROOT / "src" / rel
        if not p.exists():
            assert f"`{rel}`" in changes, f"{rel} was removed but is not documented"
            continue
        if _content_sha(p) != record["content_sha256"][rel]:
            assert f"`{rel}`" in changes, f"{rel} differs from the main project but is not in src/bdsl/CHANGES_FROM_MAIN.md"
    added = [p.relative_to(REAL_ROOT / "src").as_posix() for p in (REAL_ROOT / "src/bdsl").rglob("*.py")
             if p.relative_to(REAL_ROOT / "src").as_posix() not in record["files"]]
    for rel in added:
        assert f"`{rel}`" in changes, f"new file {rel} is not documented"


def test_shipped_assets_match_their_recorded_hashes():
    import yaml
    cfg = yaml.safe_load((REAL_ROOT / "config/extraction.yaml").read_text(encoding="utf-8"))["mediapipe"]
    model = REAL_ROOT / cfg["model_file"]
    if not model.is_file():
        pytest.skip("model asset not present in this copy")
    assert hashlib.sha256(model.read_bytes()).hexdigest() == cfg["model_sha256"]
    assert (REAL_ROOT / "assets/avatar/Base_Female.vrm").stat().st_size > 1_000_000
