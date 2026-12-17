"""Dataset preparation chain with the real MediaPipe model.

SYNTHETIC: spreadsheets and videos are generated here (moving shapes, no person). MediaPipe runs
for real on them, finds no body, and the video must be reported as FAILED (never filled with
invented landmarks).
REAL DATASET (skipped when the videos are not found): one real clip through the same extractor.
"""
import json
from argparse import Namespace
from pathlib import Path

import numpy as np
import pytest

from bdsl.full.common import Context, read_csv, read_json, write_csv
from conftest import REAL_ROOT


def _workbooks(root, indexes):
    import openpyxl
    meta = root / "data/metadata"
    meta.mkdir(parents=True, exist_ok=True)
    glosses = {i: f"আমি যাই {i}" for i in indexes}
    for path, rows in ((meta / "FinalSheet2.xlsx", [["Index", "Names"]] + [[i, glosses[i]] for i in indexes]),
                       (meta / "FinalSheet2_paired.xlsx", [["Index", "Gloss (Names)", "Bangla_Sentence", "Sentence_Type"]]
                        + [[i, glosses[i], glosses[i] + "।", "same_as_gloss"] for i in indexes])):
        book = openpyxl.Workbook()
        for row in rows:
            book.active.append(row)
        book.save(path)
    write_csv(meta / "paired_split.csv", [{"Index": i, "Split": "train" if i < 3 else "val", "Block_ID": "",
                                           "Prior_Exposure": "false", "Review_Flags": ""} for i in indexes])


def _video(path, frames=20, seed=0):
    import cv2
    rng = np.random.default_rng(seed)
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 30, (160, 120))
    assert writer.isOpened()
    for t in range(frames):
        img = np.full((120, 160, 3), 40, np.uint8)
        cv2.circle(img, (20 + 5 * t, 60), 12, [int(v) for v in rng.integers(0, 255, 3)], -1)
        writer.write(img)
    writer.release()


def _ctx(root):
    return Context(Namespace(project_root=root, work_dir=None, input_dir=None, config=None, lab_config=None,
                             device="cpu", video_root=None, refresh_hashes=False, model_file=None, workers=2,
                             benchmark=False, source=None, paired=None))


@pytest.mark.mediapipe
def test_chain_on_synthetic_videos_reports_no_person_as_failure(lab_root, tmp_path, monkeypatch):
    from bdsl.full import data, features
    model = REAL_ROOT / "assets/models/holistic_landmarker.task"
    if not model.is_file():
        pytest.skip("MediaPipe model asset not present")
    (lab_root / "assets/models").mkdir(parents=True)
    (lab_root / "assets/models/holistic_landmarker.task").write_bytes(model.read_bytes())
    indexes = [0, 1, 2, 3]
    _workbooks(lab_root, indexes)
    videos = tmp_path / "videos"
    videos.mkdir()
    for i in indexes:
        _video(videos / f"{i}.mp4", seed=i)
    (lab_root / "config/lab_pc.yaml").write_text((lab_root / "config/lab_pc.yaml").read_text(encoding="utf-8")
                                                 .replace("split_policy: frozen_reference", "") +
                                                 "\n", encoding="utf-8")
    import yaml
    s = yaml.safe_load((lab_root / "config/lab_pc.yaml").read_text(encoding="utf-8"))
    s["dataset"]["split_policy"] = "recompute"
    (lab_root / "config/lab_pc.yaml").write_text(yaml.safe_dump(s), encoding="utf-8")
    ctx = _ctx(lab_root)
    assert data.pairs(ctx)["rows"] == 4
    m = data.manifest(ctx)
    assert m["rows"] == 4 and m["unique_video_hashes"] == 4
    assert read_json(ctx.path("data/DATASET_DISCOVERY.json"))["status"] == "PASS"
    assert data.split(ctx)["counts"]["train"] + data.split(ctx)["counts"]["val"] + data.split(ctx)["counts"]["test"] == 4
    result = features.extract(ctx)
    failures = read_csv(ctx.path("qc/extraction_failures.csv"))
    assert result["status"] == "INCOMPLETE" and result["available"] == 0 and len(failures) == 4
    assert all("shoulder" in f["error"] or "body" in f["error"] for f in failures)
    assert not list(ctx.path("features/by_sha").glob("*.npz"))            # nothing invented
    assert not list(ctx.path("features/by_sha").glob(".*"))               # no intermediates left
    with pytest.raises(ValueError, match="missing"):
        features.finalize_data(ctx)                                       # freeze refuses incomplete data


@pytest.mark.mediapipe
def test_extraction_refuses_a_different_mediapipe_model(lab_root):
    from bdsl.full.features import extraction_spec
    (lab_root / "assets/models").mkdir(parents=True)
    (lab_root / "assets/models/holistic_landmarker.task").write_bytes(b"not the approved model")
    with pytest.raises(ValueError, match="hash"):
        extraction_spec(_ctx(lab_root))


def test_missing_videos_stop_the_manifest_with_a_report(lab_root, tmp_path):
    from bdsl.full import data
    _workbooks(lab_root, [0, 1, 2])
    (tmp_path / "videos").mkdir()
    _video(tmp_path / "videos/0.mp4")
    ctx = _ctx(lab_root)
    data.pairs(ctx)
    with pytest.raises(ValueError, match="missing"):
        data.manifest(ctx)
    report = read_json(ctx.path("data/DATASET_DISCOVERY.json"))
    assert report["missing"] == ["1", "2"] and report["missing_count"] == 2


def _real_video_dir():
    import os
    from bdsl.settings import load_settings
    folder = Path(os.environ.get("BDSL_VIDEO_DIR") or load_settings(REAL_ROOT)["dataset"]["video_dir"])
    return folder if (folder / "2794.mp4").is_file() else None


@pytest.mark.mediapipe
@pytest.mark.real_dataset
def test_real_clip_gives_valid_masked_features(tmp_path):
    """REAL DATASET: one recorded clip through MediaPipe Holistic and the 208-value conversion."""
    folder = _real_video_dir()
    if folder is None:
        pytest.skip("real dataset videos not found (set dataset.video_dir or BDSL_VIDEO_DIR)")
    from bdsl.features.extract import extract_clip
    from bdsl.full.features import _convert, hand_absence, load_feature
    from bdsl.settings import extraction_config
    cfg = extraction_config(REAL_ROOT)
    raw = tmp_path / "raw.npz"
    extract_clip(str(folder / "2794.mp4"), str(raw), "video", 15.0, cfg["landmarker"], cfg["model_file"], {"index": "2794"})
    with np.load(raw, allow_pickle=False) as z:
        mask = z["mask"].astype(bool)
        assert mask[:, 0].mean() > 0.9 and mask[:, 3].mean() > 0.9           # body and face found
        assert np.isnan(z["lhand_world"][~mask[:, 1]]).all()                  # missing hands stay NaN
        absence = hand_absence(z)
    out = tmp_path / "feature.npz"
    _convert(raw, out, {"max_gap": 5, "feature_version": "test", "source_sha256": "x"})
    d = load_feature(out)
    assert d["x"].shape[1] == 208 and np.isfinite(d["x"]).all()
    assert (d["x"][~d["mask"][:, 2], 90:153] == 0).all()                      # masked values are zero, not guesses
    assert d["meta"]["hand_absence"] == absence
    names = [str(n) for n in d["blend_names"]]
    from labpc.demo import BLENDSHAPES
    assert names == BLENDSHAPES                                               # demo uses MediaPipe's real order
