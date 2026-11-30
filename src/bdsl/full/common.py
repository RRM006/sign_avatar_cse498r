"""Shared full-study paths, immutable fingerprints and explicit status records."""
from __future__ import annotations
import csv
import hashlib
import io
import json
import math
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
import yaml
from ..io import atomic_write_json, atomic_write_text, sha256_file, sha256_text_canonical
from ..paths import find_project_root

MODELS = ("model_a", "model_b", "attn_bigru", "progressive")
MOTION_MODELS = MODELS[1:]
SEEDS = (42, 43, 44)
LABEL_SOURCE = "FinalSheet2.xlsx:Names joined by Index"
NORMALIZER = "full-v1-nfc-punctuation-whitespace"
def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
def norm(text):
    return re.sub(r"\s+", " ", re.sub(r"[\u0964?!.,]", " ", unicodedata.normalize("NFC", str(text)))).strip()
def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))
def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def write_csv(path, rows, fields=None):
    rows = list(rows)
    fields = fields or list(dict.fromkeys(k for row in rows for k in row))
    if not fields:
        raise ValueError("An empty table needs explicit columns")
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n", extrasaction="raise")
    w.writeheader()
    w.writerows(rows)
    return atomic_write_text(path, buf.getvalue())
def clean(value):
    """JSON-safe missing values; never turn an unmeasured/undefined score into zero."""
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if hasattr(value, "item"):
        return clean(value.item())
    return None if isinstance(value, float) and not math.isfinite(value) else value
def save_json(path, value):
    return atomic_write_json(path, clean(value))
def yes(value):
    return str(value).lower() in ("true", "1", "yes")
def index(value):
    if isinstance(value, bool):
        raise ValueError("Boolean Index")
    if isinstance(value, float) and not value.is_integer():
        raise ValueError("Noninteger Index")
    text = str(int(value)) if isinstance(value, (int, float)) else str(value)
    if not re.fullmatch(r"\d+", text):
        raise ValueError(f"Invalid Index: {value!r}")
    return str(int(text))

class Context:
    def __init__(self, args):
        self.root = Path(args.project_root).resolve() if getattr(args, "project_root", None) else find_project_root()
        self.out = Path(getattr(args, "work_dir", None) or self.root / "versions/full_v1").resolve()
        self.input = Path(getattr(args, "input_dir", None) or self.out).resolve()
        if self.out.is_relative_to(self.root) and not any(self.out.is_relative_to(self.root / p) for p in ("work", "versions/full_v1")):
            raise ValueError("Full-study outputs must use the private work/full_v1 or versions/full_v1 roots")
        for historical in ("versions/k400", "versions/pilot50", "dataset", "shared"):
            p = (self.root / historical).resolve()
            if self.out == p or self.out.is_relative_to(p):
                raise ValueError("Full-study outputs cannot overwrite historical/source roots")
        config = Path(getattr(args, "config", None) or self.root / "configs/full_v1/study.yaml")
        self.config = yaml.safe_load(config.read_text(encoding="utf-8"))
        self.args = args
    def path(self, rel):
        return self.out / rel
    def source(self, rel):
        p = self.input / rel
        return p if p.exists() else self.out / rel
    def record(self, step, step_status, **info):
        if "status" in info:
            info["artifact_status"] = info.pop("status")
        return save_json(self.path(f"state/steps/{step}.json"), {"step": step, "status": step_status, "at": utc(), **info})
    def frozen(self):
        p = self.source("data/DATA_FREEZE.json")
        freeze = read_json(p)
        if freeze.get("status") != "READY":
            raise ValueError("Data freeze is not READY; inspect QC/failure reports")
        for rel, h in freeze["files"].items():
            q = self.source(rel)
            if not q.is_file() or sha256_text_canonical(q) != h:
                raise ValueError(f"Frozen input changed: {rel}")
        return freeze
    def rows(self, split, *, final=False, canonical=False):
        if split == "test" and (not final or not getattr(self, "_final_access", False)):
            raise ValueError("Test rows are reserved for the consumed final-evaluation attempt")
        rows = read_csv(self.source(f"data/{split}.csv"))
        out = [r for r in rows if r["split"] == split]
        if canonical:
            out = [r for r in out if r["index"] == r["canonical_index"]]
        return out
    def fingerprints(self):
        data = self.frozen()
        prep = read_json(self.source("preprocessing/PREPROCESS.json"))
        return {"data_hash": data["data_hash"], "split_hash": data["split_hash"],
                "feature_hash": data["feature_hash"], "annotation_hash": data["annotation_hash"],
                "preprocess_hash": prep["preprocess_hash"]}
