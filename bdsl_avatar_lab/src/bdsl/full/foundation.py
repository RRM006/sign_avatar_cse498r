"""Reproducibility helpers without data access, package installation or a clean-tree gate.

Transport SHA-256 checks exact bytes; content SHA-256 only normalises UTF-8 BOM/line endings.
It does not normalise spelling, whitespace inside records, CSV ordering or field values.
"""
from __future__ import annotations

import csv
import hashlib
import importlib
import io
import json
import os
import platform
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from ..io import atomic_write_json, atomic_write_text, canonical_text_bytes, sha256_file
from ..provenance import code_provenance

# Provenance snapshot (stored as source.zip in every run): all bdsl_avatar_lab source text.
SOURCE_FILES = {"pyproject.toml", "setup.sh", "prepare_dataset.sh", "train.sh", "evaluate.sh", "run_ui.sh",
                "verify.sh", "status.sh", "requirements/lab-linux.txt"}
SOURCE_TREES = {
    "src": {".py"},
    "tests": {".py"},
    "config": {".yaml", ".yml"},
    "scripts": {".sh", ".py"},
    "web": {".js", ".html", ".css"},
}
# Run identity. A trained checkpoint may only be loaded by the same TRAINING code that produced it,
# and a study freeze also pins the EVALUATION code. App, server, UI, tests and docs are outside
# both scopes, so they can be improved after training without invalidating the models.
TRAINING_CODE = ("src/bdsl/full/common.py", "src/bdsl/full/data.py", "src/bdsl/full/features.py",
                 "src/bdsl/full/extract_worker.py", "src/bdsl/full/dataset.py", "src/bdsl/full/training.py",
                 "src/bdsl/full/motion_models.py", "src/bdsl/models/text2gloss.py", "src/bdsl/models/gloss2motion.py",
                 "src/bdsl/features/extract.py", "src/bdsl/features/normalize.py", "src/bdsl/features/layout.py",
                 "src/bdsl/data/video.py", "src/bdsl/io.py")
EVALUATION_CODE = ("src/bdsl/full/evaluation.py", "src/bdsl/full/metrics.py", "src/bdsl/full/protocol.py",
                   "src/bdsl/full/reference.py", "src/bdsl/eval/motion_metrics.py", "src/bdsl/eval/text_metrics.py",
                   "src/bdsl/models/baselines.py", "src/bdsl/retrieval.py")
SNAPSHOT_MANIFEST = "CODE_SNAPSHOT.json"


def fingerprint(path: Path, *, text: bool = False) -> dict:
    data = Path(path).read_bytes()
    result = {"bytes": len(data), "transport_sha256": hashlib.sha256(data).hexdigest()}
    if text:
        data.decode("utf-8-sig")  # never apply a text digest to undecodable binary data
        result["content_sha256"] = hashlib.sha256(canonical_text_bytes(data)).hexdigest()
        result["content_method"] = "utf8-bom-and-line-endings-v1"
    return result


def allowed_source_name(name: str) -> bool:
    p = PurePosixPath(name)
    if p.is_absolute() or "\\" in name or ":" in name or any(x in ("", ".", "..") for x in name.split("/")):
        return False
    if name in SOURCE_FILES:
        return True
    if any(x.startswith(".") or x == "__pycache__" for x in p.parts):
        return False
    return any(name.startswith(tree + "/") and p.suffix in suffixes
               for tree, suffixes in SOURCE_TREES.items())


def _source_paths(root: Path) -> list[Path]:
    found = [root / name for name in SOURCE_FILES if (root / name).is_file()]
    for tree, suffixes in SOURCE_TREES.items():
        folder = root / tree
        if folder.exists():
            found.extend(p for p in folder.rglob("*") if p.is_file() and p.suffix in suffixes)
    out = []
    for p in sorted(set(found)):
        rel = p.relative_to(root).as_posix()
        if not allowed_source_name(rel):
            continue
        if not p.resolve().is_relative_to(root):
            raise ValueError(f"Source path escapes root: {rel}")
        for ancestor in (p, *p.parents):
            if ancestor == root:
                break
            if ancestor.is_symlink() or (hasattr(ancestor, "is_junction") and ancestor.is_junction()):
                raise ValueError(f"Linked source path is not allowed: {rel}")
        out.append(p)
    return out


def _content_digest(files: dict) -> str:
    lines = "".join(f"{p}\0{files[p]['content_sha256']}\n" for p in sorted(files))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def snapshot_code(root: Path, output: Path) -> dict:
    """Snapshot current allowlisted bytes, including uncommitted edits; never git archive HEAD.

    This foundation snapshot covers the listed Python/configuration/helper sources. Future full_v1
    notebook wrappers and environment payloads must be added explicitly at the packaging step.
    """
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.is_relative_to(root) and not output.relative_to(root).parts[0].startswith("workspace"):
        raise ValueError("In-project snapshots belong under the workspace folder")
    receipt_path = output.with_suffix(".json")
    if output.exists() or receipt_path.exists():
        raise FileExistsError(f"Refusing to overwrite snapshot or receipt: {output}")
    payloads = {p.relative_to(root).as_posix(): p.read_bytes() for p in _source_paths(root)}
    if not payloads or "pyproject.toml" not in payloads:
        raise ValueError("No complete source tree found")
    entries = {}
    for name, data in payloads.items():
        data.decode("utf-8-sig")
        entries[name] = {"bytes": len(data), "transport_sha256": hashlib.sha256(data).hexdigest(),
                         "content_sha256": hashlib.sha256(canonical_text_bytes(data)).hexdigest()}
    manifest = {
        "schema": "bdsl-code-snapshot-v1",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "code": code_provenance(root), "files": entries, "content_sha256": _content_digest(entries),
        "content_method": "sorted-relative-path-NUL-canonical-text-sha256-LF-v1",
        "scope": "allowlisted working source bytes; no dataset, run, model or notebook output",
    }
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(payloads.items()):
            archive.writestr(zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0)), data,
                             compress_type=zipfile.ZIP_DEFLATED)
        archive.writestr(SNAPSHOT_MANIFEST, json.dumps(manifest, sort_keys=True, ensure_ascii=False).encode("utf-8"))
    receipt = {"schema": manifest["schema"], "snapshot": output.name, "file_count": len(payloads),
               "snapshot_sha256": hashlib.sha256(buf.getvalue()).hexdigest(),
               "code_content_sha256": manifest["content_sha256"], "code": manifest["code"]}
    # Exclusive creation prevents accidental replacement even if another process wrote meanwhile.
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as f:
        f.write(buf.getvalue())
        f.flush()
        os.fsync(f.fileno())
    with receipt_path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(receipt, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    return receipt


def verify_snapshot(path: Path, receipt: dict | None = None) -> dict:
    """Verify without extracting or importing archived code."""
    if receipt is not None and sha256_file(path) != receipt["snapshot_sha256"]:
        raise ValueError("Snapshot transport hash differs from receipt")
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or SNAPSHOT_MANIFEST not in names:
            raise ValueError("Duplicate archive entries or missing snapshot manifest")
        manifest = json.loads(archive.read(SNAPSHOT_MANIFEST))
        if manifest.get("schema") != "bdsl-code-snapshot-v1":
            raise ValueError("Unsupported snapshot schema")
        entries = manifest["files"]
        if set(names) != set(entries) | {SNAPSHOT_MANIFEST}:
            raise ValueError("Unlisted or missing archive files")
        for name, wanted in entries.items():
            if not allowed_source_name(name):
                raise ValueError(f"Forbidden snapshot path: {name}")
            data = archive.read(name)
            if (len(data) != wanted["bytes"] or hashlib.sha256(data).hexdigest() != wanted["transport_sha256"]
                    or hashlib.sha256(canonical_text_bytes(data)).hexdigest() != wanted["content_sha256"]):
                raise ValueError(f"Snapshot payload hash mismatch: {name}")
        content = _content_digest(entries)
        if content != manifest["content_sha256"] or (receipt and content != receipt["code_content_sha256"]):
            raise ValueError("Snapshot content digest mismatch")
    return {"status": "PASS", "file_count": len(entries), "content_sha256": content,
            "snapshot_sha256": sha256_file(path), "code": manifest["code"]}


def environment_report(root: Path) -> dict:
    """Actual imports/device inventory only. Does not open data or run a model."""
    checks = {}
    for name in ("numpy", "yaml", "openpyxl", "cv2", "matplotlib", "torch", "mediapipe", "pytest", "sacrebleu"):
        try:
            module = importlib.import_module(name)
            checks[name] = {"status": "PASS", "version": getattr(module, "__version__", "UNKNOWN")}
        except Exception as exc:
            checks[name] = {"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}
    device = {"cuda_available": False, "gpu_names": [], "gpu_vram_bytes": []}
    if checks["torch"]["status"] == "PASS":
        try:
            import torch
            device["cuda_available"] = bool(torch.cuda.is_available())
            device["gpu_names"] = [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())]
            device["gpu_vram_bytes"] = [torch.cuda.get_device_properties(i).total_memory
                                        for i in range(torch.cuda.device_count())]
        except Exception as exc:
            checks["torch_device"] = {"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}
    return {"schema": "bdsl-foundation-environment-v1",
            "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "status": "PASS" if all(c["status"] == "PASS" for c in checks.values()) else "FAIL",
            "python": sys.version, "python_executable": sys.executable, "platform": platform.platform(),
            "code": code_provenance(root), "imports": checks, "device": device,
            "evidence": "runtime inspection only; no training, data QC or model metric"}


def finalize_outputs(root: Path, event: dict) -> Path:
    """Write the final state event BEFORE hashing it. No state mutation follows this function."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    state_path = root / "STATE.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"events": []}
    state.setdefault("events", []).append(dict(event))
    atomic_write_json(state_path, state)
    rows = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.name != "OUTPUT_MANIFEST.csv":
            if not p.resolve().is_relative_to(root.resolve()) or p.is_symlink():
                raise ValueError(f"Linked output escapes the manifest root: {p.name}")
            rows.append({"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size,
                         "sha256": sha256_file(p)})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["path", "bytes", "sha256"], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return atomic_write_text(root / "OUTPUT_MANIFEST.csv", buf.getvalue())


def scoped_digest(root: Path, files) -> str:
    """Line-ending independent digest of an explicit file list (missing files count as changes)."""
    root = Path(root)
    entries = {}
    for rel in files:
        p = root / rel
        entries[rel] = {"content_sha256": hashlib.sha256(canonical_text_bytes(p.read_bytes())).hexdigest()
                        if p.is_file() else "MISSING"}
    return _content_digest(entries)
