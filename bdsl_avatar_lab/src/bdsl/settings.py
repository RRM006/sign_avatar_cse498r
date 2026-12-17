"""Read config/lab_pc.yaml (machine settings) and config/study.yaml (research settings).

Machine settings say where things are and how much hardware to use. Research settings define the
study (models, losses, seeds, selection). Only the hardware memory knobs are copied from the lab
settings into the study configuration, and they are recorded in every run (config hash).

Environment overrides (useful for tests and one-off runs):
    BDSL_LAB_CONFIG   another lab settings file
    BDSL_VIDEO_DIR    raw video folder
    BDSL_WORKSPACE    workspace folder
"""

from __future__ import annotations

import copy
import os
from pathlib import Path

import yaml

SETTINGS_FILE = "config/lab_pc.yaml"
STUDY_FILE = "config/study.yaml"
EXTRACTION_FILE = "config/extraction.yaml"
SPLIT_POLICIES = ("frozen_reference", "recompute")
DEVICES = ("auto", "cuda", "cpu")
# Copied from hardware settings into the study config. They decide how clips are grouped into one
# forward pass; the optimizer step still averages over effective_batch clips.
HARDWARE_TO_STUDY = ("physical_batch", "frame_budget", "validation_batch")
# Keys that never change a trained model; excluded from the run identity so a time limit or a
# checkpoint interval can change without blocking a resume.
NON_RESULT_KEYS = ("session_seconds", "checkpoint_steps", "validation_batch")

# The Lab PC tools (src/labpc/inputs.py) make the paired workbook and the draft split inside the
# workspace from FinalSheet2.xlsx and point paired_workbook/draft_split there for every preparation
# run; the defaults below are only used by the research modules when called directly. The split is
# made on this PC (recompute); frozen_reference needs a split file under reference_dir.
DEFAULTS = {
    "dataset": {"video_dir": "data/raw_videos", "source_workbook": "data/metadata/FinalSheet2.xlsx",
                "paired_workbook": "data/metadata/FinalSheet2_paired.xlsx",
                "draft_split": "data/metadata/paired_split.csv",
                "review_sample": "data/metadata/manual_review_sample.csv",
                "reference_dir": "data/research_reference", "split_policy": "recompute"},
    "workspace_dir": "workspace",
    "hardware": {"device": "auto", "gpu": "auto", "extract_workers": 6, "manifest_workers": 4, "physical_batch": 8,
                 "frame_budget": 7200, "validation_batch": 16},
    "training": {"models": ["model_a", "model_b", "attn_bigru", "progressive"], "seeds": [42, 43, 44],
                 "session_hours": 0},
    "app": {"host": "127.0.0.1", "port": 8765, "seed": 42, "device": "auto", "max_input_chars": 500,
            "open_browser": True},
}
PATH_KEYS = ("video_dir", "source_workbook", "paired_workbook", "draft_split", "review_sample", "reference_dir")


def _merge(base: dict, update: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (update or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def _resolve(root: Path, value) -> Path:
    p = Path(os.path.expanduser(str(value)))
    return (p if p.is_absolute() else root / p).resolve()


def load_settings(root: Path, path: str | os.PathLike | None = None) -> dict:
    """Validated lab settings with absolute paths. Raises ValueError with a plain message."""
    root = Path(root).resolve()
    file = Path(path or os.environ.get("BDSL_LAB_CONFIG") or root / SETTINGS_FILE)
    if not file.is_absolute():
        file = root / file
    raw = yaml.safe_load(file.read_text(encoding="utf-8")) if file.is_file() else None
    if file.is_file() and not isinstance(raw, dict):
        raise ValueError(f"{file} is not a YAML mapping")
    s = _merge(DEFAULTS, raw or {})
    s["_file"] = str(file)
    s["_file_found"] = file.is_file()
    if os.environ.get("BDSL_VIDEO_DIR"):
        s["dataset"]["video_dir"] = os.environ["BDSL_VIDEO_DIR"]
    if os.environ.get("BDSL_WORKSPACE"):
        s["workspace_dir"] = os.environ["BDSL_WORKSPACE"]
    for key in PATH_KEYS:
        s["dataset"][key] = str(_resolve(root, s["dataset"][key]))
    s["workspace_dir"] = str(_resolve(root, s["workspace_dir"]))
    problems = []
    if s["dataset"]["split_policy"] not in SPLIT_POLICIES:
        problems.append(f"dataset.split_policy must be one of {SPLIT_POLICIES}")
    for section, key in (("hardware", "device"), ("app", "device")):
        if s[section][key] not in DEVICES:
            problems.append(f"{section}.{key} must be one of {DEVICES}")
    gpu = s["hardware"]["gpu"]
    if not (isinstance(gpu, str) and gpu.strip().lower() == "auto") and \
            (isinstance(gpu, bool) or not isinstance(gpu, int) or gpu < 0):
        problems.append("hardware.gpu must be auto or a GPU number such as 0 or 1 (as shown by nvidia-smi)")
    for key in ("extract_workers", "manifest_workers", "physical_batch", "frame_budget", "validation_batch"):
        v = s["hardware"][key]
        if not isinstance(v, int) or isinstance(v, bool) or v < 1:
            problems.append(f"hardware.{key} must be a positive whole number")
    port = s["app"]["port"]
    if not isinstance(port, int) or not 1024 <= port <= 65535:
        problems.append("app.port must be a whole number between 1024 and 65535")
    if not isinstance(s["training"]["seeds"], list) or not all(isinstance(x, int) for x in s["training"]["seeds"]):
        problems.append("training.seeds must be a list of whole numbers")
    allowed_models = {"model_a", "model_b", "attn_bigru", "progressive"}
    if not set(s["training"]["models"]) <= allowed_models:
        problems.append(f"training.models may only contain {sorted(allowed_models)}")
    hours = s["training"]["session_hours"]
    if not isinstance(hours, (int, float)) or hours < 0:
        problems.append("training.session_hours must be 0 (no limit) or a positive number")
    if problems:
        raise ValueError(f"Problems in {file}: " + "; ".join(problems))
    return s


def study_config(root: Path, settings: dict, path: str | os.PathLike | None = None) -> dict:
    """Research config plus the recorded hardware memory knobs."""
    file = Path(path) if path else Path(root) / STUDY_FILE
    config = yaml.safe_load(file.read_text(encoding="utf-8"))
    for key in HARDWARE_TO_STUDY:
        config[key] = settings["hardware"][key]
    longest = round(config["max_seconds"] * config["fps"])
    if config["frame_budget"] < longest:
        raise ValueError(f"hardware.frame_budget ({config['frame_budget']}) must be at least {longest} "
                         "(one clip of the study's maximum length)")
    if config["physical_batch"] > config["effective_batch"]:
        raise ValueError("hardware.physical_batch may not exceed the study's effective_batch "
                         f"({config['effective_batch']}); that would change the optimizer batch")
    return config


def extraction_config(root: Path) -> dict:
    cfg = yaml.safe_load((Path(root) / EXTRACTION_FILE).read_text(encoding="utf-8"))["mediapipe"]
    cfg["model_file"] = str(_resolve(Path(root), cfg["model_file"]))
    return cfg


def result_config(config: dict) -> dict:
    """The part of the study config that defines a trained model (its identity)."""
    return {k: v for k, v in config.items() if k not in NON_RESULT_KEYS}
