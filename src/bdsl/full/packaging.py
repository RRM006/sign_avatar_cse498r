"""Strict feature-only Kaggle export and hash-verified result transport. No upload or installation."""
from __future__ import annotations
import importlib.metadata
import json
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath
from ..io import sha256_file, sha256_text_canonical
from .common import read_csv, read_json, write_csv, save_json, utc, digest
from .foundation import snapshot_code, verify_snapshot, finalize_outputs
from .features import load_feature

DATA_FILES = ("paired_manifest.csv", "PAIR_PROVENANCE.json", "manifest.csv", "aliases.csv", "groups.csv",
              "exposure.csv", "SPLIT_REPORT.json", "split.csv", "train.csv", "val.csv", "test.csv", "features.csv", "DATA_FREEZE.json")
PREP_FILES = ("standardizer.npz", "vocab.json", "LENGTH_POLICY.json", "PREPROCESS.json")
EXTRA_FILES = {"README_KAGGLE.md", "CODE_SNAPSHOT.json", "code/source_snapshot.zip", "code/source_snapshot.json",
               "requirements/requirements_kaggle.lock", "requirements/ENVIRONMENT.json", "PACKAGE_REPORT.json"}

def safe_relative(name):
    p = PurePosixPath(name)
    if p.is_absolute() or "\\" in name or ":" in name or any(v in ("", ".", "..") for v in name.split("/")):
        raise ValueError(f"Unsafe relative payload path: {name}")
    return p

def allowed_payload(name):
    p = safe_relative(name)
    if name in EXTRA_FILES: return True
    if name.startswith("data/"): return name[5:] in DATA_FILES
    if name.startswith("preprocessing/"): return name[len("preprocessing/"):] in PREP_FILES
    if name.startswith("features/by_sha/"):
        import re
        return bool(re.fullmatch(r"features/by_sha/[0-9a-f]{64}\.npz", name))
    if name.startswith("notebooks/"): return len(p.parts) == 2 and p.suffix == ".ipynb"
    if name.startswith("configs/"): return name == "configs/study.yaml"
    return False

def _files(root):
    root = Path(root).resolve()
    result = []
    for p in sorted(root.rglob("*")):
        if not p.is_file(): continue
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError("Linked payload path is not allowed")
        result.append(p)
    return result

def write_manifest(root, name):
    rows = [{"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
            for p in _files(root) if p.name != name]
    write_csv(root / name, rows, ["path", "bytes", "sha256"])
    return rows

def verify_manifest(root, name, *, package_scope=False):
    root = Path(root).resolve()
    rows = read_csv(root / name)
    names = [r["path"] for r in rows]
    if len(names) != len(set(names)): raise ValueError("Duplicate manifest paths")
    actual = {p.relative_to(root).as_posix() for p in _files(root) if p.name != name}
    if actual != set(names): raise ValueError("Unlisted or missing transport files")
    for r in rows:
        safe_relative(r["path"])
        if package_scope and not allowed_payload(r["path"]): raise ValueError(f"Forbidden package payload: {r['path']}")
        p = root / r["path"]
        if p.stat().st_size != int(r["bytes"]) or sha256_file(p) != r["sha256"]:
            raise ValueError(f"Transport hash mismatch: {r['path']}")
    return rows

def verify_package(root):
    root = Path(root).resolve()
    rows = verify_manifest(root, "UPLOAD_MANIFEST.csv", package_scope=True)
    verify_snapshot(root / "code/source_snapshot.zip", read_json(root / "CODE_SNAPSHOT.json"))
    freeze = read_json(root / "data/DATA_FREEZE.json")
    if freeze["status"] != "READY": raise ValueError("Package data are not frozen READY")
    for name, value in freeze["files"].items():
        if sha256_text_canonical(root / name) != value: raise ValueError(f"Frozen table differs: {name}")
    inventory = read_csv(root / "data/features.csv")
    expected = {r["sha256"] for r in inventory}
    if expected != {p.stem for p in (root / "features/by_sha").glob("*.npz")}:
        raise ValueError("Feature inventory coverage differs")
    for r in inventory:
        path = root / f"features/by_sha/{r['sha256']}.npz"
        feature = load_feature(path)
        if sha256_file(path) != r["feature_sha256"] or feature["meta"]["source_sha256"] != r["sha256"]:
            raise ValueError("Feature identity differs")
        # Strict keys/shapes permit derived expression coefficients, no pixel/dense face arrays.
        if any("path" in str(k).lower() or ":\\" in str(v) for k, v in feature["meta"].items()):
            raise ValueError("Private local path in feature metadata")
    for p in (root / "notebooks").glob("*.ipynb"):
        nb = read_json(p)
        if nb["nbformat"] != 4 or not nb["cells"]: raise ValueError("Invalid notebook schema")
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                if cell.get("outputs") or cell.get("execution_count") is not None:
                    raise ValueError("Distribution notebook includes output/history")
                compile("".join(cell["source"]), str(p), "exec")
    return {"status": "PASS", "files": len(rows), "bytes": sum(int(r["bytes"]) for r in rows),
            "features": len(inventory), "data_hash": freeze["data_hash"],
            "evidence": "Artifact privacy/schema/hash checks; Kaggle execution not implied"}

def package(ctx):
    frozen = ctx.frozen()
    if not ctx.source("preprocessing/PREPROCESS.json").exists():
        raise ValueError("Complete preprocessing first")
    target = Path(ctx.args.out or ctx.root / "work/export/full_v1/kaggle_package").resolve()
    if not target.is_relative_to(ctx.root / "work/export/full_v1"):
        raise ValueError("Upload staging belongs under ignored work/export/full_v1")
    if target.exists(): raise FileExistsError("Choose a new package directory; existing releases are immutable")
    target.mkdir(parents=True)
    def copy(source, name):
        destination = target / name; destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    for name in DATA_FILES: copy(ctx.source(f"data/{name}"), f"data/{name}")
    for name in PREP_FILES: copy(ctx.source(f"preprocessing/{name}"), f"preprocessing/{name}")
    for r in read_csv(ctx.source("data/features.csv")):
        copy(ctx.source(f"features/by_sha/{r['sha256']}.npz"), f"features/by_sha/{r['sha256']}.npz")
    for p in sorted((ctx.root / "versions/full_v1/notebooks").glob("*.ipynb")):
        copy(p, f"notebooks/{p.name}")
    if len(list((target / "notebooks").glob("*.ipynb"))) != 10:
        raise ValueError("All ten operational notebooks are required")
    config_file = Path(ctx.args.config or ctx.root / "configs/full_v1/study.yaml")
    copy(config_file, "configs/study.yaml")
    copy(ctx.root / "versions/full_v1/README_KAGGLE.md", "README_KAGGLE.md")
    receipt = snapshot_code(ctx.root, target / "code/source_snapshot.zip")
    save_json(target / "CODE_SNAPSHOT.json", receipt)
    versions = {}
    for name in ("numpy", "PyYAML", "sacrebleu", "matplotlib", "openpyxl", "pytest", "nbformat", "torch"):
        try: versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError: versions[name] = "MISSING"
    required = ("numpy", "PyYAML", "sacrebleu", "matplotlib", "openpyxl", "pytest", "nbformat")
    if any(versions[k] == "MISSING" for k in required):
        raise ValueError("Required environment dependency missing; no fabricated version pin or installation")
    lock = "# Actual PC versions. Do not install over Kaggle CUDA torch. No automatic install.\n"
    lock += "".join(f"{k}=={versions[k]}\n" for k in required)
    (target / "requirements").mkdir(exist_ok=True)
    (target / "requirements/requirements_kaggle.lock").write_text(lock, encoding="utf-8")
    save_json(target / "requirements/ENVIRONMENT.json", {"python": sys.version, "measured_pc_versions": versions,
              "kaggle_versions": "UNKNOWN until notebook 00 executes", "cuda_torch_policy": "Keep and record Kaggle preinstalled CUDA torch"})
    save_json(target / "PACKAGE_REPORT.json", {"status": "BUILT_PENDING_VERIFY", "at": utc(), "data_hash": frozen["data_hash"],
              "raw_videos": False, "raw_face_mesh": False, "uploads_performed": False, "kaggle_execution": "NOT_RUN"})
    write_manifest(target, "UPLOAD_MANIFEST.csv")
    result = verify_package(target)
    ctx.record("P15", "ARTIFACT_VERIFIED_KAGGLE_UNVERIFIED", **result, folder=str(target))
    return result | {"folder": str(target), "upload": "NOT_PERFORMED"}

def collect_outputs(ctx):
    # State/logs first, then transport hashes. Do not mutate state after finalization.
    contract = {"schema": "full-v1-return-v1", "fingerprints": ctx.fingerprints(), "at": utc(),
                "code_content_sha256": __import__("bdsl.full.training", fromlist=["code_digest"]).code_digest(ctx.root)}
    save_json(ctx.path("STATE_CONTRACT.json"), contract)
    final = ctx.path("state/FINAL_TEST_STATE.json")
    event = {"kind": "OUTPUTS_FINALIZED", "at": utc(), "final_state": read_json(final).get("state") if final.exists() else "NOT_ATTEMPTED"}
    finalize_outputs(ctx.out, event)
    target = Path(ctx.args.out or ctx.out.parent / f"full_v1_results_{utc().replace(':','').replace('-','')}.zip")
    if target.resolve().is_relative_to(ctx.out): raise ValueError("Results ZIP must be outside its own input tree")
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for p in _files(ctx.out): z.write(p, f"full_v1/{p.relative_to(ctx.out).as_posix()}")
    return {"status": "PASS", "zip": str(target), "sha256": sha256_file(target), "bytes": target.stat().st_size,
            "meaning": "Training state/metrics transport, not proof of model quality"}

def verify_return(root):
    root = Path(root).resolve()
    rows = verify_manifest(root, "OUTPUT_MANIFEST.csv")
    contract = read_json(root / "STATE_CONTRACT.json")
    return {"status": "PASS", "files": len(rows), "contract": contract}
