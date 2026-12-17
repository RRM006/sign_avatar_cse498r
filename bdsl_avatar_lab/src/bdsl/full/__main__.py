"""Low-level study steps (the Lab PC scripts call these through `python -m labpc`).

Use these directly only for debugging, e.g.  PYTHONPATH=src python -m bdsl.full qc
Source videos and spreadsheets are only read.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

COMMANDS = ("env-check", "pairs", "manifest", "split", "extract", "qc", "freeze-data", "preprocess", "benchmark",
            "train-text", "train-motion", "baselines", "evaluate-text", "validate-study", "freeze",
            "mark-final-attempt", "evaluate-final", "retrieve")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in COMMANDS:
        p = sub.add_parser(command)
        add_common(p)
        if command == "manifest":
            p.add_argument("--video-root", type=Path)
            p.add_argument("--refresh-hashes", action="store_true")
        if command == "extract":
            p.add_argument("--video-root", type=Path)
            p.add_argument("--model-file", type=Path)
            p.add_argument("--workers", type=int)
            p.add_argument("--benchmark", action="store_true")
        if command == "benchmark":
            p.add_argument("--models", nargs="+", choices=["model_b", "attn_bigru", "progressive"],
                           default=["model_b", "attn_bigru", "progressive"])
            p.add_argument("--split", choices=["train", "val"], default="val")
        if command in ("train-text", "train-motion"):
            add_training(p, command == "train-motion")
        if command in ("baselines", "evaluate-text"):
            p.add_argument("--split", choices=["train", "val"], default="val")
        if command in ("mark-final-attempt", "evaluate-final"):
            p.add_argument("--confirm-final", action="store_true")
            if command == "evaluate-final":
                p.add_argument("--ticket", type=Path)
        if command == "retrieve":
            p.add_argument("--query", required=True)
            p.add_argument("--pool", choices=["train", "val", "train+val", "all"])
    return parser


def add_common(p):
    p.add_argument("--project-root", type=Path)
    p.add_argument("--lab-config", type=Path, help="another lab settings file (default config/lab_pc.yaml)")
    p.add_argument("--work-dir", type=Path, help="workspace folder (default from config/lab_pc.yaml)")
    p.add_argument("--input-dir", type=Path)
    p.add_argument("--config", type=Path, help="another study config (default config/study.yaml)")
    p.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")


def add_training(p, motion):
    p.add_argument("--seeds", type=int, nargs="+")
    p.add_argument("--resume", default="auto", help="auto (continue the latest matching run), new, or a run folder")
    p.add_argument("--session-seconds", type=int)
    p.add_argument("--max-steps", type=int)
    p.add_argument("--overfit", type=int, default=0)
    if motion:
        p.add_argument("--model", choices=["model_b", "attn_bigru", "progressive"], required=True)


def run(args) -> dict:
    from .common import Context
    if args.command == "env-check":
        from ..paths import find_project_root
        from .foundation import environment_report
        return environment_report(args.project_root or find_project_root())
    ctx = Context(args)
    command = args.command
    if command in ("pairs", "manifest", "split"):
        from . import data
        return data.split(ctx) if command == "split" else getattr(data, command)(ctx)
    if command in ("extract", "qc", "preprocess", "freeze-data"):
        from . import features
        return features.finalize_data(ctx) if command == "freeze-data" else getattr(features, command)(ctx)
    if command in ("train-text", "train-motion", "benchmark"):
        from . import training
        if command == "benchmark":
            return training.benchmark(ctx)
        return training.train(ctx, "model_a" if command == "train-text" else args.model)
    if command in ("baselines", "evaluate-text", "validate-study"):
        from . import evaluation
        if command == "baselines":
            return evaluation.evaluate_motion_runs(ctx, args.split, baselines_only=True)
        if command == "evaluate-text":
            return evaluation.evaluate_text_runs(ctx, args.split)
        return evaluation.validate_study(ctx)
    if command in ("freeze", "mark-final-attempt", "evaluate-final"):
        from . import protocol
        return getattr(protocol, {"mark-final-attempt": "mark_attempt", "evaluate-final": "evaluate_final"}.get(command, command))(ctx)
    from . import reference
    return reference.retrieve(ctx)


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        from .common import clean
        print(json.dumps(clean(run(args)), ensure_ascii=False, indent=2, default=str))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
