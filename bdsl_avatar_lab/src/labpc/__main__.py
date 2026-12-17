"""Lab PC command line. The ./*.sh scripts call these; you can also run them directly:

    .venv/bin/python -m labpc run-all          (what bash run_all.sh starts in the background)
    .venv/bin/python -m labpc find-videos      (find the dataset videos and save their folder)
    .venv/bin/python -m labpc status
    .venv/bin/python -m labpc check
    .venv/bin/python -m labpc prepare [--subset N] [--step STEP] [--workers N]
    .venv/bin/python -m labpc train [--check | --quick] [--models ...] [--seeds ...] [--fresh] [--allow-cpu]
    .venv/bin/python -m labpc evaluate [--freeze | --final]
    .venv/bin/python -m labpc export [--with-last]   (results + evidence into workspace/exports/)
    .venv/bin/python -m labpc serve [--port N] [--no-browser]
    .venv/bin/python -m labpc verify [--env | --e2e]

Every command accepts --workspace (another workspace folder, e.g. an engineering subset) and
--config (another lab settings file). check, train, evaluate, serve and verify also accept
--gpu N (which NVIDIA card to use, numbered as in nvidia-smi; default hardware.gpu = auto).
"""
from __future__ import annotations

import argparse
import json
import sys


def parser():
    p = argparse.ArgumentParser(prog="labpc", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp, gpu=False):
        sp.add_argument("--workspace", help="workspace folder (default: workspace_dir in config/lab_pc.yaml)")
        sp.add_argument("--config", help="lab settings file (default: config/lab_pc.yaml)")
        if gpu:
            sp.add_argument("--gpu", help="GPU number as shown by nvidia-smi, or auto (default: hardware.gpu)")
        return sp

    common(sub.add_parser("status", help="where everything stands and the next step"))
    common(sub.add_parser("run-all", help="prepare -> GPU check -> train -> validation report, resumable"))
    common(sub.add_parser("find-videos", help="find the dataset videos and save their folder in the settings"))
    c = common(sub.add_parser("check", help="environment checks (nothing is installed)"), gpu=True)
    c.add_argument("--quick", action="store_true", help="skip the network check")
    c = common(sub.add_parser("prepare", help="dataset preparation with MediaPipe"))
    c.add_argument("--subset", type=int, default=0, help="ENGINEERING subset of N short videos (separate workspace)")
    c.add_argument("--step", choices=["inputs", "pairs", "manifest", "split", "extract", "qc", "freeze-data", "preprocess",
                                      "report"])
    c.add_argument("--workers", type=int, help="parallel MediaPipe processes (default: hardware.extract_workers)")
    c = common(sub.add_parser("train", help="train Model A and the three motion families"), gpu=True)
    c.add_argument("--check", action="store_true", help="2-minute engineering check of the GPU path")
    c.add_argument("--quick", action="store_true", help="3 epochs per run (engineering subset only)")
    c.add_argument("--models", nargs="+", choices=["model_a", "model_b", "attn_bigru", "progressive"])
    c.add_argument("--seeds", nargs="+", type=int)
    c.add_argument("--fresh", action="store_true", help="start new runs instead of continuing the latest ones")
    c.add_argument("--allow-cpu", action="store_true", help="allow training without a CUDA GPU (very slow)")
    c.add_argument("--device", choices=["auto", "cuda", "cpu"])
    c = common(sub.add_parser("evaluate", help="validation report, study freeze, one-time final test"), gpu=True)
    g = c.add_mutually_exclusive_group()
    g.add_argument("--freeze", action="store_true")
    g.add_argument("--final", action="store_true")
    c.add_argument("--device", choices=["auto", "cuda", "cpu"])
    c = common(sub.add_parser("export", help="copy results and evidence into one folder (workspace/exports/)"))
    c.add_argument("--with-last", action="store_true", help="also copy last.pt (only needed to continue training elsewhere)")
    c = common(sub.add_parser("serve", help="start the local avatar app"), gpu=True)
    c.add_argument("--port", type=int)
    c.add_argument("--host")
    c.add_argument("--device", choices=["auto", "cuda", "cpu"])
    c.add_argument("--no-browser", action="store_true")
    c = common(sub.add_parser("verify", help="automated verification"), gpu=True)
    g = c.add_mutually_exclusive_group()
    g.add_argument("--env", action="store_true", help="environment only")
    g.add_argument("--e2e", action="store_true", help="end-to-end with trained models")
    c.add_argument("pytest_args", nargs="*", help="extra pytest arguments")
    return p


def choose_gpu(lab_config, override):
    """Pick one NVIDIA card before PyTorch starts (see labpc/gpu.py) and say which one."""
    from . import gpu
    from .common import settings
    choice = gpu.select(settings(lab_config)["hardware"]["gpu"], override)
    if choice["env_set"] or choice["index"] is not None:
        print(gpu.describe(choice), flush=True)
    return choice


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    ws, cfg = args.workspace, args.config
    try:
        if hasattr(args, "gpu"):
            choose_gpu(cfg, args.gpu)
        if args.command == "run-all":
            from .pipeline import run as run_all
            return 0 if run_all(cfg)["status"] == "DONE" else 1
        if args.command == "find-videos":
            from .pipeline import ensure_videos
            ensure_videos(cfg)
            return 0
        if args.command == "status":
            from .status import show
            show(cfg, ws)
            return 0
        if args.command == "check" or (args.command == "verify" and args.env):
            from .checks import print_report, run_checks
            report = run_checks(quick=getattr(args, "quick", False), lab_config=cfg)
            print_report(report)
            return 0 if report["status"] != "FAIL" else 1
        if args.command == "prepare":
            from .prepare import run
            result = run(subset=args.subset, only=args.step, lab_config=cfg, work_dir=ws, workers=args.workers)
            print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
            return 0 if result["status"] == "PASS" else 1
        if args.command == "train":
            from .train import run
            result = run(models=args.models, seeds=args.seeds, fresh=args.fresh, quick=args.quick, check=args.check,
                         allow_cpu=args.allow_cpu, lab_config=cfg, work_dir=ws, device=args.device)
            return 0 if result["status"] in ("COMPLETE", "PASS") else 1
        if args.command == "evaluate":
            from .evaluate import run
            result = run(freeze=args.freeze, final=args.final, lab_config=cfg, work_dir=ws, device=args.device)
            print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
            return 0 if result["status"] not in ("CANCELLED",) else 1
        if args.command == "export":
            from .export import run
            result = run(lab_config=cfg, work_dir=ws, with_last=args.with_last)
            print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
            return 0
        if args.command == "serve":
            from .server import serve
            serve(lab_config=cfg, work_dir=ws, device=args.device, port=args.port, host=args.host,
                  open_browser=False if args.no_browser else None)
            return 0
        if args.command == "verify":
            from .verify import end_to_end, run_tests
            if args.e2e:
                return 0 if end_to_end(cfg, ws)["status_overall"] == "PASS" else 1
            from .checks import print_report, run_checks
            report = run_checks(quick=True, lab_config=cfg)
            print_report(report)
            return run_tests(args.pytest_args)
    except KeyboardInterrupt:
        print("\nStopped by you. Finished work is kept; run the same command again to continue.")
        return 130
    except Exception as exc:
        print(f"\nERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        print("See docs/TROUBLESHOOTING.md. Full details are in the log file of this command.", file=sys.stderr)
        if "--debug" in sys.argv or __import__("os").environ.get("LABPC_DEBUG"):
            raise
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
