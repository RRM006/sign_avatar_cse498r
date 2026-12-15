"""Lab PC changes: settings, video discovery, frozen split policy, hand-absence QC, training identity,
batched validation and the engineering subset. All data here is SYNTHETIC."""
import json
import time
from argparse import Namespace
from pathlib import Path

import numpy as np
import pytest
import torch
import yaml

from bdsl.full.common import Context, read_csv, read_json, write_csv
from bdsl.settings import load_settings, result_config, study_config
from conftest import REAL_ROOT, make_root


# ---------------------------------------------------------------- settings
def test_settings_resolve_relative_paths_and_env_overrides(lab_root, monkeypatch, tmp_path):
    s = load_settings(lab_root)
    assert Path(s["workspace_dir"]) == (lab_root / "workspace").resolve()
    assert Path(s["dataset"]["source_workbook"]) == (lab_root / "data/metadata/FinalSheet2.xlsx").resolve()
    monkeypatch.setenv("BDSL_VIDEO_DIR", str(tmp_path / "elsewhere"))
    assert Path(load_settings(lab_root)["dataset"]["video_dir"]) == (tmp_path / "elsewhere").resolve()


@pytest.mark.parametrize("override,message", [
    ({"dataset": {"split_policy": "random"}}, "split_policy"),
    ({"app": {"port": 80}}, "app.port"),
    ({"hardware": {"frame_budget": 0}}, "frame_budget"),
    ({"hardware": {"extract_workers": 0}}, "extract_workers"),
    ({"training": {"models": ["gpt"]}}, "training.models")])
def test_settings_reject_bad_values_with_plain_messages(tmp_path, override, message):
    root = make_root(tmp_path, **override)
    with pytest.raises(ValueError, match=message):
        load_settings(root)


def test_hardware_knobs_cannot_change_the_optimizer_batch(lab_root):
    s = load_settings(lab_root)
    s["hardware"]["physical_batch"] = 64
    with pytest.raises(ValueError, match="effective_batch"):
        study_config(lab_root, s)
    s["hardware"]["physical_batch"] = 2
    s["hardware"]["frame_budget"] = 10                # shorter than one maximum-length clip (30 frames)
    with pytest.raises(ValueError, match="frame_budget"):
        study_config(lab_root, s)


def test_shipped_settings_and_study_config_load():
    s = load_settings(REAL_ROOT)
    config = study_config(REAL_ROOT, s)
    assert config["effective_batch"] == 8 and config["seeds"] == [42, 43, 44]
    assert config["frame_budget"] >= 900 * config["physical_batch"]
    assert "session_seconds" not in result_config(config) and "learning_rate" in result_config(config)


def test_workspace_may_not_be_a_source_folder(lab_root):
    for bad in (lab_root, lab_root / "src", lab_root / "data" / "x"):
        with pytest.raises(ValueError, match="workspace"):
            Context(Namespace(project_root=lab_root, work_dir=bad, input_dir=None, config=None, lab_config=None))


# ---------------------------------------------------------------- discovery and split policy
def test_video_discovery_reports_missing_extra_and_nested(tmp_path):
    from bdsl.full.data import discover_videos
    folder = tmp_path / "v"
    (folder / "sub").mkdir(parents=True)
    for name in ("1.mp4", "2.MP4", "99.mp4", "notes.txt", "x.mp4"):
        (folder / name).write_bytes(b"0")
    (folder / "sub/3.mp4").write_bytes(b"0")
    report, found = discover_videos(folder, ["1", "2", "3"])
    assert report["status"] == "FAIL" and report["missing"] == ["3"] and report["extra_not_in_spreadsheet"] == ["99"]
    assert report["mp4_in_subfolders"] == 1 and "subfolders" in report["problem"]
    assert set(found) == {"1", "2"} and "x.mp4" in report["unexpected_files"]
    report, _ = discover_videos(tmp_path / "missing", ["1"])
    assert report["status"] == "FAIL" and not report["exists"]


def _manifest_rows(n):
    return [dict(index=str(i), sha256=f"h{i}", gloss_norm=f"g{i}", bangla_norm=f"s{i}", draft_block="",
                 draft_split="", prior_exposure=False) for i in range(1, n + 1)]


def test_frozen_reference_split_is_kept_and_new_leakage_is_reported_not_fixed(lab_root):
    from bdsl.full.data import apply_reference_split, make_split
    ctx = Context(Namespace(project_root=lab_root, work_dir=None, input_dir=None, config=None, lab_config=None))
    ref = [dict(index=str(i), split=s, block_id=f"block_{i}", prior_exposure="False")
           for i, s in zip(range(1, 5), ("train", "train", "val", "test"))]
    write_csv(lab_root / "data/research_reference/split.csv", ref)
    rows = make_split(_manifest_rows(4))
    out, report = apply_reference_split(ctx, rows, links=[(1, 3)])
    assert [r["split"] for r in out] == ["train", "train", "val", "test"]
    assert report["status"] == "PASS_WITH_LEAKAGE_WARNINGS"
    assert report["leakage_warnings"][0]["type"] == "segment_link_crosses_split"
    out, report = apply_reference_split(ctx, rows, links=[(1, 2)])
    assert report["status"] == "PASS" and report["leakage_warning_count"] == 0
    with pytest.raises(ValueError, match="absent"):
        apply_reference_split(ctx, make_split(_manifest_rows(5)), links=[])


def test_shipped_reference_split_has_no_leakage():
    ref = read_csv(REAL_ROOT / "data/research_reference/split.csv")
    for field in ("sha256", "gloss_norm", "bangla_norm", "block_id"):
        seen = {}
        for r in ref:
            seen.setdefault(r[field], set()).add(r["split"])
        assert all(len(v) == 1 for v in seen.values()), field
    assert {r["split"] for r in ref} == {"train", "val", "test"} and len(ref) == 5010


# ---------------------------------------------------------------- MediaPipe QC helpers
def test_hand_absence_separates_out_of_frame_from_detection_misses():
    from bdsl.full.features import hand_absence
    t = 6
    mask = np.ones((t, 4), np.uint8)
    mask[:, 1] = [1, 0, 0, 0, 1, 1]            # left hand missing in frames 1-3
    mask[3, 0] = 0                              # frame 3 has no pose at all
    img = np.full((t, 33, 3), 0.5, np.float32)
    vis = np.ones((t, 33), np.float32)
    img[2, 15, 1] = 1.3                         # frame 2: left wrist below the picture
    z = {"mask": mask, "pose_img": img, "pose_vis": vis}
    left = hand_absence(z)["left"]
    assert left == {"frames": 6, "detected": 3, "missing": 3, "missing_no_pose": 1,
                    "in_frame_missing": 1, "out_of_frame_missing": 1}


def test_convert_never_invents_a_missing_body(tmp_path):
    from bdsl.full.features import _convert
    t = 5
    arrays = {"t_ms": np.arange(t) * 66.7, "src_t_ms": np.arange(t) * 66.7, "src_frame": np.arange(t),
              "pose_world": np.full((t, 33, 3), np.nan, np.float32), "pose_img": np.full((t, 33, 3), np.nan, np.float32),
              "pose_vis": np.full((t, 33), np.nan, np.float32), "lhand_world": np.full((t, 21, 3), np.nan, np.float32),
              "rhand_world": np.full((t, 21, 3), np.nan, np.float32), "lhand_img": np.full((t, 21, 3), np.nan, np.float32),
              "rhand_img": np.full((t, 21, 3), np.nan, np.float32), "blendshapes": np.full((t, 52), np.nan, np.float32),
              "head_rot": np.full((t, 3), np.nan, np.float32), "mask": np.zeros((t, 4), np.uint8),
              "blendshape_names": np.array([""] * 52), "meta": np.array(json.dumps({"frames": t}))}
    temp = tmp_path / "raw.npz"
    np.savez(temp, **arrays)
    with pytest.raises(ValueError, match="shoulder|body"):
        _convert(temp, tmp_path / "out.npz", {"max_gap": 5})
    assert not (tmp_path / "out.npz").exists()


# ---------------------------------------------------------------- training changes
def test_batched_validation_prediction_equals_one_by_one(prepared):
    from bdsl.full.training import make_model, predict_motion, predict_motion_batch
    ctx, rows = prepared
    data = Data_(ctx)
    val = data.rows("train") + data.rows("val")
    for name in ("model_b", "attn_bigru", "progressive"):
        torch.manual_seed(3)
        model = make_model(name, data, ctx.config)
        model.eval()
        batched = predict_motion_batch(model, data, val, torch.device("cpu"))
        for r, b in zip(val, batched):
            single = predict_motion(model, data, r, torch.device("cpu"))
            assert len(single["z"]) == len(b["z"]), name
            assert np.allclose(single["z"], b["z"], atol=1e-4), name


def Data_(ctx):
    from bdsl.full.dataset import Data
    return Data(ctx)


def test_time_limit_change_does_not_block_resume(prepared):
    from bdsl.full import training
    ctx, _ = prepared
    ctx.args.max_steps = 1
    first = training.train_seed(ctx, "model_a", 42, float("inf"), "auto")
    assert first["status"] == "interrupted"
    ctx.config["session_seconds"] = 999999          # not part of the run identity
    ctx.config["checkpoint_steps"] = 7
    ctx.args.max_steps = None
    second = training.train_seed(ctx, "model_a", 42, float("inf"), "auto")
    assert second["run_dir"] == first["run_dir"] and second["status"] == "completed"
    ctx.config["learning_rate"] = 0.5               # a result-defining change starts a NEW run
    third = training.train_seed(ctx, "model_a", 42, float("inf"), "auto")
    assert third["run_dir"] != first["run_dir"]


def test_failed_run_is_kept_and_a_new_run_starts(prepared, monkeypatch):
    from bdsl.full import training
    ctx, _ = prepared
    monkeypatch.setattr(training, "masked_loss", lambda *a, **k: (torch.tensor(float("nan"), requires_grad=True), {}))
    with pytest.raises(ValueError, match="Nonfinite"):
        training.train_seed(ctx, "model_b", 42, float("inf"), "auto")
    failed = sorted(ctx.path("runs/model_b/seed42").glob("*/run.json"))
    assert read_json(failed[-1])["status"] == "failed"
    monkeypatch.undo()
    result = training.train_seed(ctx, "model_b", 42, float("inf"), "auto")
    assert result["status"] == "completed" and Path(result["run_dir"]) != failed[-1].parent
    assert read_json(failed[-1])["status"] == "failed"


def test_out_of_memory_marks_the_run_interrupted_with_advice(prepared, monkeypatch):
    from bdsl.full import training
    ctx, _ = prepared

    def boom(*a, **k):
        raise torch.cuda.OutOfMemoryError("CUDA out of memory (simulated)")
    monkeypatch.setattr(training.Data, "motion_batch", boom)
    with pytest.raises(RuntimeError, match="frame_budget"):
        training.train_seed(ctx, "model_b", 42, float("inf"), "auto")
    run = sorted(ctx.path("runs/model_b/seed42").glob("*/run.json"))[-1]
    assert read_json(run)["status"] == "interrupted"


def test_training_code_change_blocks_loading_a_trained_model(prepared):
    from bdsl.full import training
    from bdsl.full.dataset import Data
    ctx, _ = prepared
    result = training.train_seed(ctx, "model_b", 42, float("inf"), "auto")
    model, _ = training.load_run(ctx, result["run_dir"], Data(ctx), torch.device("cpu"))
    target = ctx.root / "src/bdsl/full/motion_models.py"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("# changed\n", encoding="utf-8")
    with pytest.raises(ValueError, match="training code changed"):
        training.load_run(ctx, result["run_dir"], Data(ctx), torch.device("cpu"))
    target.unlink()
    (ctx.root / "src/bdsl/full/server_ui_change.py").write_text("# app code is outside the identity\n", encoding="utf-8")
    training.load_run(ctx, result["run_dir"], Data(ctx), torch.device("cpu"))


def test_engineering_subset_never_marks_a_final_attempt(lab_root):
    from bdsl.full import protocol
    ws = lab_root / "workspace"
    ws.mkdir(parents=True)
    (ws / "SUBSET.json").write_text(json.dumps({"indexes": ["1"]}), encoding="utf-8")
    ctx = Context(Namespace(project_root=lab_root, work_dir=None, input_dir=None, config=None, lab_config=None,
                            confirm_final=True))
    assert ctx.subset == {"1"}
    with pytest.raises(ValueError, match="subset"):
        protocol.mark_attempt(ctx)
