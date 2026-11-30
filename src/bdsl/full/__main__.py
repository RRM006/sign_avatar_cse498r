"""Isolated full-study data, training, evaluation, reference, rendering and packaging commands."""
from __future__ import annotations

import argparse
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from ..io import atomic_write_json
from ..paths import find_project_root
from .foundation import environment_report, snapshot_code, verify_snapshot


def foundation_main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("env-check", "snapshot-code"):
        p = sub.add_parser(command)
        p.add_argument("--data", choices=["full_v1"], default="full_v1")
        p.add_argument("--project-root", type=Path)
        p.add_argument("--out", type=Path)
    p = sub.add_parser("verify-snapshot")
    p.add_argument("snapshot", type=Path)
    p.add_argument("--receipt", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "verify-snapshot":
            receipt = json.loads(args.receipt.read_text(encoding="utf-8")) if args.receipt else None
            report = verify_snapshot(args.snapshot, receipt)
        else:
            root = args.project_root.resolve() if args.project_root else find_project_root()
            marker = root / "pyproject.toml"
            if not marker.is_file() or 'name = "bdsl"' not in marker.read_text(encoding="utf-8"):
                raise ValueError("The selected root is not a bdsl project")
            destination = root / "work" / "full_v1" / "foundation"
            if args.command == "env-check":
                output = args.out or destination / "env_report.json"
                if output.resolve().is_relative_to(root) and not output.resolve().is_relative_to(root / "work"):
                    raise ValueError("In-project environment reports belong under ignored work/")
                report = environment_report(root)
                atomic_write_json(output, report)
            else:
                stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
                output = args.out or destination / "code" / f"source_{stamp}.zip"
                receipt = snapshot_code(root, output)
                report = verify_snapshot(output, receipt) | {"snapshot": str(output), "receipt": receipt}
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report.get("status") == "PASS" else 2
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(json.dumps({"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}))
        return 2


def main(argv=None) -> int:
    import sys
    values = list(sys.argv[1:] if argv is None else argv)
    if values and values[0] in ("env-check", "snapshot-code", "verify-snapshot"):
        return foundation_main(values)
    parser = argparse.ArgumentParser(description="Full-study pipeline. Source videos and legacy versions remain unchanged.")
    sub = parser.add_subparsers(dest="command", required=True)
    commands = ("pairs", "manifest", "split", "extract", "qc", "preprocess", "benchmark",
                "train-text", "train-motion", "baselines", "evaluate-text", "validate-study", "freeze",
                "mark-final-attempt", "evaluate-final", "retrieval-index", "retrieve", "infer", "render",
                "compose", "serve", "ui", "package", "verify-package", "collect-outputs", "verify-return")
    for command in commands:
        p = sub.add_parser(command)
        p.add_argument("--data", choices=["full_v1"], default="full_v1")
        p.add_argument("--project-root", type=Path)
        p.add_argument("--work-dir", type=Path)
        p.add_argument("--input-dir", type=Path)
        p.add_argument("--config", type=Path)
        p.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
        if command == "pairs":
            p.add_argument("--source", type=Path); p.add_argument("--paired", type=Path)
        if command == "manifest":
            p.add_argument("--video-root", type=Path); p.add_argument("--resume", action="store_true")
            p.add_argument("--refresh-hashes", action="store_true")
        if command == "split":
            p.add_argument("--finalize-data", action="store_true")
        if command == "extract":
            p.add_argument("--video-root", type=Path); p.add_argument("--model-file", type=Path)
            p.add_argument("--benchmark", action="store_true"); p.add_argument("--resume", action="store_true")
            p.add_argument("--mode", choices=["video"], default="video")
        if command == "benchmark":
            p.add_argument("--models", nargs="+", choices=["model_b", "attn_bigru", "progressive"], default=["model_b", "attn_bigru", "progressive"])
            p.add_argument("--split", choices=["train", "val"], default="val")
        if command in ("train-text", "train-motion"):
            p.add_argument("--seeds", type=int, nargs="+")
            p.add_argument("--resume", default="auto")
            p.add_argument("--session-seconds", type=int)
            p.add_argument("--max-steps", type=int)
            p.add_argument("--overfit", type=int, default=0)
            if command == "train-motion":
                p.add_argument("--model", choices=["model_b", "attn_bigru", "progressive"], required=True)
        if command in ("baselines", "evaluate-text"):
            p.add_argument("--split", choices=["train", "val"], default="val")
        if command in ("mark-final-attempt", "evaluate-final"):
            p.add_argument("--confirm-final", action="store_true")
            if command == "evaluate-final": p.add_argument("--ticket", type=Path)
        if command in ("retrieval-index", "retrieve", "infer", "ui"):
            p.add_argument("--pool", choices=["train", "val", "all"], default="train")
        if command == "retrieval-index": p.add_argument("--encoder-dir", type=Path, required=True)
        if command in ("retrieve", "infer"): p.add_argument("--query", required=True)
        if command in ("infer", "ui"): p.add_argument("--seed", type=int, default=42)
        if command in ("render", "compose"): p.add_argument("--folder", type=Path, required=True)
        if command in ("serve", "infer", "render", "ui"): p.add_argument("--port", type=int, default=8766)
        if command == "package": p.add_argument("--out", type=Path)
        if command == "verify-package": p.add_argument("--root", type=Path, required=True)
        if command == "collect-outputs": p.add_argument("--out", type=Path)
        if command == "verify-return": p.add_argument("--root", type=Path, required=True)
    args = parser.parse_args(values)
    try:
        from .common import Context, clean
        ctx = Context(args)
        command = args.command
        if command in ("pairs", "manifest", "split"):
            from . import data
            result = data.split(ctx, args.finalize_data) if command == "split" else getattr(data, command)(ctx)
        elif command in ("extract", "qc", "preprocess"):
            from . import features
            result = getattr(features, command)(ctx)
        elif command in ("train-text", "train-motion", "benchmark"):
            from . import training
            result = training.benchmark(ctx) if command == "benchmark" else training.train(ctx, "model_a" if command == "train-text" else args.model)
        elif command in ("baselines", "evaluate-text", "validate-study"):
            from . import evaluation
            if command == "baselines": result = evaluation.evaluate_motion_runs(ctx, args.split, baselines_only=True)
            elif command == "evaluate-text": result = evaluation.evaluate_text_runs(ctx, args.split)
            else: result = evaluation.validate_study(ctx)
        elif command in ("freeze", "mark-final-attempt", "evaluate-final"):
            from . import protocol
            result = getattr(protocol, {"mark-final-attempt": "mark_attempt", "evaluate-final": "evaluate_final"}.get(command, command))(ctx)
        elif command in ("retrieval-index", "retrieve"):
            from . import reference
            result = reference.build_index(ctx) if command == "retrieval-index" else reference.retrieve(ctx)
        elif command in ("infer", "render", "compose", "serve", "ui"):
            from . import rendering
            if command == "ui":
                from .ui import launch
                result = launch(ctx)
            else: result = getattr(rendering, "render_folder" if command == "render" else command)(ctx)
        else:
            from . import packaging
            result = {"package": packaging.package, "verify-package": lambda c: packaging.verify_package(c.args.root),
                      "collect-outputs": packaging.collect_outputs, "verify-return": lambda c: packaging.verify_return(c.args.root)}[command](ctx)
        print(json.dumps(clean(result), ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False))
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
