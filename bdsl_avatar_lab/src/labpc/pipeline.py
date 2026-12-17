"""The one-command run (bash run_all.sh): find the videos, then prepare -> GPU check -> train ->
validation report, each step checked before the next one starts.

Every step can be repeated safely: finished work is kept and reused, so running bash run_all.sh again
after a stop, crash or reboot continues where it stopped. The study freeze and the one-time final
test are never run here (they stay a separate, deliberate decision).
"""
from __future__ import annotations

import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

from .common import read_json, root as lab_root, say, settings as load_settings, workspace_lock

EXPECTED_VIDEOS = 5010     # rows in FinalSheet2 = video files of the dataset
MOTION = ("model_b", "attn_bigru", "progressive")
STEPS = ("prepare", "gpu_check", "train", "evaluate")
SKIP_DIRS = {"proc", "sys", "dev", "run", "snap", "usr", "lib", "lib32", "lib64", "libx32", "bin", "sbin", "boot",
             "etc", "tmp", "var", "lost+found", "__pycache__", "node_modules", ".venv", "workspace", ".cache", ".local"}
MIN_FREE_GPU_MIB = 6000
VIDEO_NAMES_HINT = "0.mp4, 1.mp4, ..., 5460.mp4"


# ---------------------------------------------------------------------------------------------- videos
def _index_key(name: str) -> int:
    stem = Path(name).stem
    return int(stem) if stem.isdigit() else 10 ** 9


def expected_video_names(s: dict | None = None) -> list[str]:
    """The dataset's video file names, read from FinalSheet2.xlsx (shipped in bdsl_avatar_lab/data/metadata).

    Each video is named after its Index in FinalSheet2 (<Index>.mp4). The Index numbers are
    0-332 and 784-5460 (5,010 videos), so the names are NOT simply 0.mp4 ... 5009.mp4.
    """
    s = s or load_settings()
    workbook = Path(s["dataset"]["source_workbook"])
    if not workbook.is_file():
        raise RuntimeError(f"FinalSheet2.xlsx is missing ({workbook}). Copy the complete bdsl_avatar_lab folder again.")
    from .sentences import read_finalsheet
    return sorted({f"{r['index']}.mp4" for r in read_finalsheet(workbook)}, key=_index_key)


def videos_in(folder: Path, names) -> int:
    """How many of the expected dataset videos are directly inside folder (not in subfolders)."""
    try:
        present = {p.name.lower() for p in Path(folder).iterdir() if p.suffix.lower() == ".mp4"}
    except OSError:
        return 0
    return sum(1 for n in names if n.lower() in present)


def missing_videos(folder: Path, names) -> list[str]:
    try:
        present = {p.name.lower() for p in Path(folder).iterdir() if p.suffix.lower() == ".mp4"}
    except OSError:
        present = set()
    return [n for n in names if n.lower() not in present]


def find_video_dirs(roots, names, max_depth=8, time_limit=300):
    """Folders (with their count of dataset videos) that directly hold dataset videos, best first."""
    names = list(names)
    markers = {names[0].lower(), names[-1].lower(), names[len(names) // 2].lower()} if names else set()
    found, seen, started = {}, set(), time.monotonic()
    for top in roots:
        top = Path(top)
        if not top.is_dir():
            continue
        base_depth = len(top.resolve().parts)
        for dirpath, dirnames, filenames in os.walk(top, followlinks=False):
            if time.monotonic() - started > time_limit:
                break
            here = Path(dirpath).resolve()
            if here in seen:
                dirnames[:] = []
                continue
            seen.add(here)
            if len(here.parts) - base_depth >= max_depth:
                dirnames[:] = []
            dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in SKIP_DIRS]
            if any(f.lower() in markers for f in filenames):
                count = videos_in(here, names)
                if count:
                    found[str(here)] = count
    return sorted(found.items(), key=lambda kv: (-kv[1], kv[0]))


def search_roots():
    home = Path.home()
    return [home, Path("/media"), Path("/mnt"), Path("/data"), Path("/srv"), Path("/home"), Path("/opt"), Path("/")]


def set_video_dir(config_file: Path, folder: str) -> None:
    """Write dataset.video_dir into config/lab_pc.yaml, keeping every comment."""
    text = Path(config_file).read_text(encoding="utf-8")
    new, n = re.subn(r"(?m)^(\s+video_dir:\s*).*$", lambda m: m.group(1) + json.dumps(str(folder)), text, count=1)
    if n != 1:
        raise ValueError(f"Could not find the 'video_dir:' line in {config_file}")
    Path(config_file).write_text(new, encoding="utf-8", newline="\n")


def ensure_videos(lab_config=None, interactive=True) -> str:
    """Make sure dataset.video_dir holds the 5,010 dataset videos; find and set the folder if needed.

    The normal place is bdsl_avatar_lab/data/raw_videos (the default). If that folder has some but not all
    videos, the copy is incomplete: this stops with the list of missing files instead of searching.
    """
    s = load_settings(lab_config)
    names = expected_video_names(s)
    total = len(names)
    current = Path(s["dataset"]["video_dir"])
    have = videos_in(current, names)
    if have == total:
        say(f"Videos: {current} ({total} of {total} dataset videos found)")
        return str(current)
    if have:
        missing = missing_videos(current, names)
        raise RuntimeError(
            f"The video folder {current} has only {have} of the {total} dataset videos, so the copy is not complete. "
            f"Missing, for example: {', '.join(missing[:8])}{' ...' if len(missing) > 8 else ''}. Copy all the videos "
            "again (docs/MANUAL_SETUP_GUIDE.md, step 3; already-copied files can be skipped), then run the command again.")
    say(f"No dataset videos in {current}. Looking for a folder with the {total} dataset videos "
        f"({VIDEO_NAMES_HINT}) on this PC. This can take a few minutes...")
    candidates = find_video_dirs(search_roots(), names)
    complete = [c for c in candidates if c[1] == total]
    choice = None
    if len(complete) == 1:
        choice = complete[0][0]
        say(f"Found: {choice} ({total} videos)")
    elif candidates and interactive and sys.stdin.isatty():
        say("Several folders with dataset videos were found:")
        for i, (path, count) in enumerate(candidates[:9], 1):
            say(f"  {i}) {path}   ({count} of {total} videos)")
        while choice is None:
            answer = input("Type the number of the right folder (or a full path): ").strip()
            if answer.isdigit() and 1 <= int(answer) <= min(9, len(candidates)):
                choice = candidates[int(answer) - 1][0]
            elif answer and Path(os.path.expanduser(answer)).is_dir():
                choice = str(Path(os.path.expanduser(answer)).resolve())
    elif interactive and sys.stdin.isatty():
        say("No folder with the dataset videos was found automatically.")
        say(f"Copy the videos into {current} (docs/MANUAL_SETUP_GUIDE.md, step 3), or open the Files app, "
            f"find the folder that contains {VIDEO_NAMES_HINT}, and copy its path.")
        while choice is None:
            answer = input("Paste the full path of that folder (or press Ctrl+C to stop): ").strip().strip("'\"")
            if answer and Path(os.path.expanduser(answer)).is_dir():
                choice = str(Path(os.path.expanduser(answer)).resolve())
            else:
                say("That folder does not exist. Try again.")
    if choice is None:
        raise RuntimeError(f"The dataset videos were not found. Copy all {total} videos into {current} "
                           "(docs/MANUAL_SETUP_GUIDE.md, step 3), or set dataset.video_dir in config/lab_pc.yaml to the "
                           f"folder that contains {VIDEO_NAMES_HINT}, then run bash run_all.sh again.")
    count = videos_in(Path(choice), names)
    if count < total:
        say(f"Note: this folder has {count} of {total} dataset videos. Preparation will list the missing ones and stop.")
    set_video_dir(Path(s["_file"]), choice)
    say(f"Saved in {s['_file']}: dataset.video_dir = {choice}")
    return choice


# ---------------------------------------------------------------------------------------------- choices
def auto_workers(threads: int, ram_gib: float) -> int:
    """Parallel MediaPipe processes: half the CPU threads, about 1.5 GB RAM each, at most 12."""
    by_cpu = max(1, threads // 2)
    by_ram = max(1, int((ram_gib - 8) / 1.5))
    return max(1, min(12, by_cpu, by_ram))


def machine_ram_gib() -> float:
    try:
        text = Path("/proc/meminfo").read_text()
        return int(re.search(r"MemTotal:\s+(\d+)", text).group(1)) / 2 ** 20
    except (OSError, AttributeError):
        return 16.0


def gpu_plan(gpus, models):
    """[(gpu_index, [models])]: two jobs when two GPUs have room (Progressive alone on one), else one."""
    usable = [g for g in (gpus or []) if g["memory_total_mib"] - g["memory_used_mib"] >= MIN_FREE_GPU_MIB]
    usable.sort(key=lambda g: (g["memory_used_mib"], g["utilization_pct"], -g["index"]))
    models = list(models)
    if not usable:
        return []
    if len(usable) >= 2 and "progressive" in models and len(models) > 1:
        return [(usable[0]["index"], [m for m in models if m != "progressive"]), (usable[1]["index"], ["progressive"])]
    return [(usable[0]["index"], models)]


# ---------------------------------------------------------------------------------------------- run
class Run:
    """Runs the steps as child processes ('python -m labpc ...'), each with its own log file."""

    def __init__(self, lab_config=None):
        self.lab_config = lab_config
        self.s = load_settings(lab_config)
        self.ws = Path(self.s["workspace_dir"])
        self.logs = self.ws / "logs"
        self.logs.mkdir(parents=True, exist_ok=True)
        self.state_file = self.ws / "state/RUN_ALL.json"
        self.children = []
        self.state = read_json(self.state_file) if self.state_file.exists() else {"steps": {}}

    # -------------------------------------------------------------- bookkeeping
    def mark(self, step, status, **info):
        self.state["steps"][step] = {"status": status, "at": time.strftime("%Y-%m-%d %H:%M:%S"), **info}
        self.state["updated"] = time.strftime("%Y-%m-%d %H:%M:%S")
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        self.state_file.write_text(json.dumps(self.state, indent=2, ensure_ascii=False), encoding="utf-8")

    def spawn(self, name, args):
        """Start 'python -m labpc ARGS' in the background with its own log; returns (process, log)."""
        log = self.logs / f"run_all_{name}_{time.strftime('%Y%m%d_%H%M%S')}.log"
        cmd = [sys.executable, "-m", "labpc", *args]
        if self.lab_config:
            cmd += ["--config", str(self.lab_config)]
        handle = open(log, "w", encoding="utf-8")
        process = subprocess.Popen(cmd, cwd=lab_root(), stdout=handle, stderr=subprocess.STDOUT, env=os.environ.copy())
        self.children.append(process)
        say(f"  started: {' '.join(args)}  (log: {log})")
        return process, log

    def wait(self, jobs):
        codes = []
        for process, log in jobs:
            codes.append(process.wait())
            if process in self.children:
                self.children.remove(process)
        return codes

    def stop_children(self, *_):
        for process in list(self.children):
            if process.poll() is None:
                process.terminate()
        for process in list(self.children):
            try:
                process.wait(timeout=60)
            except subprocess.TimeoutExpired:
                process.kill()
        raise KeyboardInterrupt

    @staticmethod
    def tail(log, lines=15):
        try:
            return "\n".join(Path(log).read_text(encoding="utf-8", errors="replace").splitlines()[-lines:])
        except OSError:
            return ""

    def fail(self, step, message, log=None):
        self.mark(step, "FAILED", message=message, log=str(log) if log else None)
        say(f"\nSTOPPED at step '{step}': {message}")
        if log:
            say(f"Last lines of {log}:\n{self.tail(log)}")
        say("Fix the cause (docs/MANUAL_SETUP_GUIDE.md, Appendix C), then run bash run_all.sh again. "
            "Finished work is kept.")
        self.write_summary(f"Stopped at step '{step}': {message}")
        return {"status": "FAILED", "step": step, "message": message}

    # -------------------------------------------------------------- checks
    def prepared(self):
        freeze = self.ws / "data/DATA_FREEZE.json"
        return freeze.exists() and read_json(freeze).get("status") == "READY" and (self.ws / "preprocessing/PREPROCESS.json").exists()

    def check_passed(self):
        p = self.ws / "reports/ENGINEERING_CHECK.json"
        return p.exists() and read_json(p).get("status") == "PASS"

    def training_rows(self):
        rows = []
        for model in self.s["training"]["models"]:
            for seed in self.s["training"]["seeds"]:
                runs = sorted((self.ws / f"runs/{model}/seed{seed}").glob("*/run.json"))
                rows.append({"model": model, "seed": seed, "status": read_json(runs[-1])["status"] if runs else "not started"})
        return rows

    # -------------------------------------------------------------- the steps
    def run(self):
        previous = signal.signal(signal.SIGTERM, self.stop_children)
        try:
            return self._run()
        finally:
            signal.signal(signal.SIGTERM, previous)

    def _run(self):
        with workspace_lock(self.ws, "run_all"):
            self.state["started"] = self.state.get("started") or time.strftime("%Y-%m-%d %H:%M:%S")
            say(f"One-command run started {time.strftime('%Y-%m-%d %H:%M:%S')}. Workspace: {self.ws}")
            for step in STEPS:
                result = getattr(self, f"step_{step}")()
                if result is not None:
                    return result
            self.mark("done", "DONE")
            self.write_summary("Finished. Open the app with ./run_ui.sh")
            say("\nALL STEPS FINISHED. Open the app with:  ./run_ui.sh")
            return {"status": "DONE"}

    def step_prepare(self):
        if self.prepared():
            self.mark("prepare", "DONE", note="already prepared")
            say("Step 1/4 preparation: already done")
            return None
        workers = auto_workers(os.cpu_count() or 4, machine_ram_gib())
        say(f"Step 1/4 preparation with MediaPipe ({workers} parallel processes)")
        self.mark("prepare", "RUNNING", workers=workers)
        process, log = self.spawn("prepare", ["prepare", "--workers", str(workers)])
        code = self.wait([(process, log)])[0]
        if code != 0 or not self.prepared():
            return self.fail("prepare", "the dataset preparation did not finish (see its log and "
                             "workspace/reports/PREPROCESSING_REPORT.md)", log)
        self.mark("prepare", "DONE", log=str(log))
        return None

    def step_gpu_check(self):
        if self.check_passed():
            self.mark("gpu_check", "DONE", note="already passed")
            say("Step 2/4 GPU check: already passed")
            return None
        say("Step 2/4 GPU check (a few minutes; tiny test runs, never results)")
        self.mark("gpu_check", "RUNNING")
        process, log = self.spawn("gpu_check", ["train", "--check"])
        code = self.wait([(process, log)])[0]
        if code != 0 or not self.check_passed():
            return self.fail("gpu_check", "the GPU check did not pass", log)
        self.mark("gpu_check", "DONE", log=str(log))
        return None

    def step_train(self):
        rows = self.training_rows()
        todo_models = [m for m in self.s["training"]["models"] if any(r["model"] == m and r["status"] != "completed" for r in rows)]
        if not todo_models:
            self.mark("train", "DONE", note="all runs completed")
            say("Step 3/4 training: all runs already completed")
            return None
        from .gpu import list_gpus
        plan = gpu_plan(list_gpus(), todo_models)
        if not plan:
            return self.fail("train", "no NVIDIA GPU with at least 6 GB free memory was found (check nvidia-smi)")
        say(f"Step 3/4 training {len(rows) - sum(r['status'] == 'completed' for r in rows)} remaining runs on "
            + " and ".join(f"GPU {g} ({', '.join(m)})" for g, m in plan))
        self.mark("train", "RUNNING", plan=[{"gpu": g, "models": m} for g, m in plan])
        jobs = [self.spawn(f"train_gpu{g}", ["train", "--gpu", str(g), "--models", *models]) for g, models in plan]
        codes = self.wait(jobs)
        rows = self.training_rows()
        if any(r["status"] != "completed" for r in rows):
            bad = next((log for (p, log), c in zip(jobs, codes) if c != 0), jobs[0][1])
            return self.fail("train", "not every training run completed", bad)
        self.mark("train", "DONE", logs=[str(log) for _, log in jobs])
        return None

    def step_evaluate(self):
        say("Step 4/4 validation report (the test set is NOT used)")
        self.mark("evaluate", "RUNNING")
        process, log = self.spawn("evaluate", ["evaluate"])
        code = self.wait([(process, log)])[0]
        if code != 0 or not (self.ws / "reports/VALIDATION_SUMMARY.md").exists():
            return self.fail("evaluate", "the validation report was not written", log)
        self.mark("evaluate", "DONE", log=str(log))
        return None

    # -------------------------------------------------------------- summary
    def write_summary(self, headline):
        rows = self.training_rows()
        lines = ["# One-command run", "", f"Updated {time.strftime('%Y-%m-%d %H:%M:%S')}", "", f"**{headline}**", "",
                 "| Step | Status | Time |", "|---|---|---|"]
        for step in (*STEPS, "done"):
            info = self.state["steps"].get(step)
            if info:
                lines.append(f"| {step} | {info['status']} | {info['at']} |")
        lines += ["", "## Training runs", "", "| Model | Seed | Status |", "|---|---|---|"]
        lines += [f"| {r['model']} | {r['seed']} | {r['status']} |" for r in rows]
        lines += ["", "## Results", "",
                  "- Preparation report: `workspace/reports/PREPROCESSING_REPORT.md`",
                  "- Validation report: `workspace/reports/VALIDATION_SUMMARY.md`",
                  "- Checkpoints: `workspace/runs/<model>/seed<N>/<run>/best.pt`",
                  "- App: `./run_ui.sh`, then http://127.0.0.1:8765/",
                  "- Study freeze and the one-time final test are separate decisions (`./evaluate.sh --freeze`, `--final`)."]
        out = self.ws / "reports/RUN_ALL_SUMMARY.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(lab_config=None):
    runner = Run(lab_config)
    try:
        return runner.run()
    except KeyboardInterrupt:
        for step, info in list(runner.state["steps"].items()):
            if info.get("status") == "RUNNING":
                runner.mark(step, "STOPPED")
        say("\nStopped. Finished work is kept. Run bash run_all.sh to continue.")
        return {"status": "STOPPED"}


def progress(lab_config=None) -> str:
    """Short text for ./status.sh and bash run_all.sh --status."""
    s = load_settings(lab_config)
    p = Path(s["workspace_dir"]) / "state/RUN_ALL.json"
    if not p.exists():
        return "not started (bash run_all.sh)"
    state = read_json(p)
    steps = state.get("steps", {})
    lock = Path(s["workspace_dir"]) / ".run_all.lock"
    running = False
    if lock.exists():
        from .common import _alive
        try:
            running = _alive(int(json.loads(lock.read_text(encoding="utf-8")).get("pid", -1)))
        except (OSError, ValueError):
            running = False
    if "done" in steps and all(steps.get(k, {}).get("status") == "DONE" for k in STEPS):
        return f"finished {steps['done']['at']}"
    current = next((k for k in STEPS if steps.get(k, {}).get("status") in ("RUNNING", "FAILED", "STOPPED")), None)
    if current:
        info = steps[current]
        status = info["status"] if (info["status"] != "RUNNING" or running) else "STOPPED (not running now)"
        return f"{current}: {status} since {info['at']}" + (f" - {info['message']}" if info.get("message") else "")
    return ("running" if running else "stopped") + f", last update {state.get('updated', '?')}"
