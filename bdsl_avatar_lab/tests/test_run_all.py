"""The one-command run (bash run_all.sh -> python -m labpc run-all). SYNTHETIC: the steps are replaced by
fake processes that only write the files a real step would write; no training happens here."""
import json
import shutil
from pathlib import Path

import pytest
import yaml

from conftest import REAL_ROOT

GPUS = [{"index": 0, "name": "RTX 3090", "memory_used_mib": 1130, "memory_total_mib": 24576, "utilization_pct": 3},
        {"index": 1, "name": "RTX 3090", "memory_used_mib": 18, "memory_total_mib": 24576, "utilization_pct": 0}]
MODELS = ["model_a", "model_b", "attn_bigru", "progressive"]


def test_worker_count_follows_cpu_and_memory():
    from labpc.pipeline import auto_workers
    assert auto_workers(32, 62) == 12          # i9-14900K, 62 GiB
    assert auto_workers(6, 24) == 3
    assert auto_workers(4, 8) == 1


def test_gpu_plan_uses_both_cards_with_progressive_alone():
    from labpc.pipeline import gpu_plan
    assert gpu_plan(GPUS, MODELS) == [(1, ["model_a", "model_b", "attn_bigru"]), (0, ["progressive"])]
    busy = [dict(GPUS[0], memory_used_mib=22000), GPUS[1]]
    assert gpu_plan(busy, MODELS) == [(1, MODELS)]
    assert gpu_plan(GPUS, ["progressive"]) == [(1, ["progressive"])]
    assert gpu_plan([], MODELS) == [] and gpu_plan(None, MODELS) == []


NAMES = [f"{i}.mp4" for i in (*range(0, 5), *range(784, 789))]    # the real naming has a gap (333-783)


def test_video_folder_is_found_and_saved_without_losing_comments(tmp_path, monkeypatch):
    from labpc import pipeline
    videos = tmp_path / "drive" / "SIGN_LANGUAGE_DATA"
    videos.mkdir(parents=True)
    for name in NAMES:
        (videos / name).write_bytes(b"x")
    partial = tmp_path / "drive" / "old_copy"
    partial.mkdir()
    (partial / "788.mp4").write_bytes(b"x")
    found = pipeline.find_video_dirs([tmp_path], NAMES)
    assert found[0] == (str(videos.resolve()), 10) and found[1][1] == 1

    config = tmp_path / "lab_pc.yaml"
    shutil.copy(REAL_ROOT / "config/lab_pc.yaml", config)
    comments = sum(1 for line in config.read_text(encoding="utf-8").splitlines() if line.strip().startswith("#"))
    pipeline.set_video_dir(config, str(videos))
    text = config.read_text(encoding="utf-8")
    assert yaml.safe_load(text)["dataset"]["video_dir"] == str(videos)
    assert sum(1 for line in text.splitlines() if line.strip().startswith("#")) == comments


def test_ensure_videos_sets_the_only_complete_folder(lab_root, tmp_path, monkeypatch):
    from labpc import pipeline
    from bdsl.settings import load_settings
    monkeypatch.setattr(pipeline, "expected_video_names", lambda s=None: NAMES)
    videos = tmp_path / "mounted" / "videos_here"
    videos.mkdir(parents=True)
    for name in NAMES:
        (videos / name).write_bytes(b"x")
    monkeypatch.setattr(pipeline, "search_roots", lambda: [tmp_path / "mounted"])
    assert pipeline.ensure_videos(interactive=False) == str(videos.resolve())
    assert load_settings(lab_root)["dataset"]["video_dir"] == str(videos.resolve())
    assert pipeline.ensure_videos(interactive=False) == str(videos.resolve())   # second call: already set


def test_an_incomplete_copy_in_the_video_folder_stops_with_the_missing_names(lab_root, tmp_path, monkeypatch):
    from labpc import pipeline
    from bdsl.settings import load_settings
    monkeypatch.setattr(pipeline, "expected_video_names", lambda s=None: NAMES)
    target = Path(load_settings(lab_root)["dataset"]["video_dir"])
    target.mkdir(parents=True)
    for name in NAMES[:7]:                                  # the copy stopped after 7 of 10 files
        (target / name).write_bytes(b"x")
    searched = []
    monkeypatch.setattr(pipeline, "search_roots", lambda: searched.append(1) or [])
    with pytest.raises(RuntimeError, match=r"only 7 of the 10 .*787\.mp4, 788\.mp4"):
        pipeline.ensure_videos(interactive=False)
    assert not searched                                     # no disk search: finish the copy instead
    (target / "786.MP4").write_bytes(b"x")                  # upper-case extension counts too
    for name in NAMES[8:]:
        (target / name).write_bytes(b"x")
    assert pipeline.ensure_videos(interactive=False) == str(target)


def test_expected_video_names_come_from_the_shipped_finalsheet():
    """The real dataset is named by its Index in FinalSheet2: 0-332 and 784-5460 (5,010 files), not 0-5009."""
    from labpc.pipeline import expected_video_names
    from bdsl.settings import load_settings
    names = expected_video_names(load_settings(REAL_ROOT))
    numbers = {int(n[:-4]) for n in names}
    assert len(names) == len(numbers) == 5010
    assert min(numbers) == 0 and max(numbers) == 5460 and "5009.mp4" in names
    assert not numbers & set(range(333, 784))


class FakeProcess:
    def __init__(self, code):
        self.code = code

    def wait(self, timeout=None):
        return self.code

    def poll(self):
        return self.code


def fake_steps(ws: Path, calls: list, fail=None):
    """A spawn() replacement: records the call and writes what the real step would write."""
    def spawn(self, name, args):
        calls.append(args)
        log = ws / "logs" / f"{name}.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(f"fake {args}\n", encoding="utf-8")
        if fail and args[0] == fail:
            return FakeProcess(1), log
        if args[0] == "prepare":
            (ws / "data").mkdir(parents=True, exist_ok=True)
            (ws / "data/DATA_FREEZE.json").write_text(json.dumps({"status": "READY"}), encoding="utf-8")
            (ws / "preprocessing").mkdir(parents=True, exist_ok=True)
            (ws / "preprocessing/PREPROCESS.json").write_text("{}", encoding="utf-8")
        elif args[:2] == ["train", "--check"]:
            (ws / "reports").mkdir(parents=True, exist_ok=True)
            (ws / "reports/ENGINEERING_CHECK.json").write_text(json.dumps({"status": "PASS"}), encoding="utf-8")
        elif args[0] == "train":
            for model in args[args.index("--models") + 1:]:
                run = ws / f"runs/{model}/seed42/run1"
                run.mkdir(parents=True, exist_ok=True)
                (run / "run.json").write_text(json.dumps({"status": "completed"}), encoding="utf-8")
        elif args[0] == "evaluate":
            (ws / "reports").mkdir(parents=True, exist_ok=True)
            (ws / "reports/VALIDATION_SUMMARY.md").write_text("# report\n", encoding="utf-8")
        return FakeProcess(0), log
    return spawn


def test_run_all_does_every_step_in_order_and_resumes(lab_root, monkeypatch):
    from labpc import gpu, pipeline
    ws = lab_root / "workspace"
    calls = []
    monkeypatch.setattr(pipeline.Run, "spawn", fake_steps(ws, calls))
    monkeypatch.setattr(gpu, "list_gpus", lambda timeout=20: GPUS)
    assert pipeline.run()["status"] == "DONE"
    assert [c[0] for c in calls] == ["prepare", "train", "train", "train", "evaluate"]
    assert calls[1][:2] == ["train", "--check"]
    assert calls[2] == ["train", "--gpu", "1", "--models", "model_a", "model_b", "attn_bigru"]
    assert calls[3] == ["train", "--gpu", "0", "--models", "progressive"]
    assert "--final" not in sum(calls, []) and "--freeze" not in sum(calls, [])
    summary = (ws / "reports/RUN_ALL_SUMMARY.md").read_text(encoding="utf-8")
    assert "Finished" in summary and "./run_ui.sh" in summary
    assert pipeline.progress().startswith("finished")
    calls.clear()
    assert pipeline.run()["status"] == "DONE"               # again: finished steps are skipped
    assert [c[0] for c in calls] == ["evaluate"]
    assert not (ws / ".run_all.lock").exists()


def test_run_all_stops_at_a_failed_step_and_says_where(lab_root, monkeypatch):
    from labpc import gpu, pipeline
    ws = lab_root / "workspace"
    calls = []
    monkeypatch.setattr(pipeline.Run, "spawn", fake_steps(ws, calls, fail="prepare"))
    monkeypatch.setattr(gpu, "list_gpus", lambda timeout=20: GPUS)
    result = pipeline.run()
    assert result["status"] == "FAILED" and result["step"] == "prepare"
    assert [c[0] for c in calls] == ["prepare"]
    assert pipeline.progress().startswith("prepare: FAILED")
    assert "Stopped at step 'prepare'" in (ws / "reports/RUN_ALL_SUMMARY.md").read_text(encoding="utf-8")


def test_run_all_refuses_training_without_a_usable_gpu(lab_root, monkeypatch):
    from labpc import gpu, pipeline
    ws = lab_root / "workspace"
    monkeypatch.setattr(pipeline.Run, "spawn", fake_steps(ws, []))
    monkeypatch.setattr(gpu, "list_gpus", lambda timeout=20: None)
    result = pipeline.run()
    assert result["status"] == "FAILED" and result["step"] == "train" and "GPU" in result["message"]


def test_launcher_never_uses_the_test_set_and_parses():
    text = (REAL_ROOT / "run_all.sh").read_text(encoding="utf-8")
    assert "--final" not in text and "--freeze" not in text.replace("never runs the study freeze", "")
    assert text.startswith("#!/usr/bin/env bash\n") and "set -euo pipefail" in text
