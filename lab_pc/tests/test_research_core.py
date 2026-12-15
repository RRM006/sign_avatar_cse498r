"""Research-core regressions ported from the main project's tests/test_full_study.py (SYNTHETIC data)."""
import time
from pathlib import Path

import numpy as np
import pytest
import torch

from bdsl.full.common import read_json
from bdsl.full.data import make_split, validate_pairs
from bdsl.full.dataset import Data, batches
from bdsl.full.features import fit_scaler, load_feature, save_npz
from bdsl.full.metrics import block_ci, derivative_amount, motion_scores, text_scores
from bdsl.full.motion_models import Progressive, build_motion, lengths_from_log
from bdsl.io import sha256_file
from conftest import tiny_config


def test_pair_source_bytes_nonblank_and_copy_type(tmp_path):
    import openpyxl
    source, paired = tmp_path / "source.xlsx", tmp_path / "paired.xlsx"
    for path, rows in ((source, [["Index", "Names"], [1, "খালা"], [2, "আমি যাই"]]),
                       (paired, [["Index", "Gloss (Names)", "Bangla_Sentence", "Sentence_Type"],
                                 [1, "খালা", "খালা।", "expanded"], [2, "আমি যাই", "আমি যাই।", "same_as_gloss"]])):
        b = openpyxl.Workbook()
        for row in rows:
            b.active.append(row)
        b.save(path)
    before = sha256_file(source)
    rows = validate_pairs(source, paired)
    assert rows[0]["type_reclassified"] and rows[0]["sentence_type"] == "same_as_gloss"
    assert rows[1]["gloss"] == "আমি যাই" and sha256_file(source) == before
    b = openpyxl.load_workbook(paired)
    b.active.cell(2, 3).value = None
    b.save(paired)
    with pytest.raises(ValueError, match="Empty input"):
        validate_pairs(source, paired)


def test_connected_duplicate_and_exposure_components():
    rows = [dict(index=str(i), sha256=f"h{i}", gloss_norm=f"g{i}", bangla_norm=f"s{i}", draft_block="",
                 draft_split="test", prior_exposure=False) for i in range(1, 6)]
    rows[0]["sha256"] = rows[1]["sha256"]
    rows[1]["bangla_norm"] = rows[2]["bangla_norm"]
    rows[2]["prior_exposure"] = True
    result = make_split(rows, [(3, 4)])
    assert len({r["block_id"] for r in result[:4]}) == 1
    assert {r["split"] for r in result[:4]} == {"val"}
    assert result[4]["split"] == "test"


def test_context_record_does_not_replace_step_status(prepared):
    ctx, _ = prepared
    ctx.record("unit", "PASS", status="READY")
    r = read_json(ctx.path("state/steps/unit.json"))
    assert r["status"] == "PASS" and r["artifact_status"] == "READY"


def test_test_population_and_feature_bytes_are_guarded(prepared):
    ctx, rows = prepared
    data = Data(ctx)
    with pytest.raises(ValueError, match="Test rows"):
        ctx.rows("test")
    with pytest.raises(ValueError, match="outside"):
        data.feature(rows[-1]["sha256"])
    with pytest.raises(ValueError, match="consumed"):
        Data(ctx, allow_test=True)
    file = ctx.path(f"features/by_sha/{rows[0]['sha256']}.npz")
    file.write_bytes(file.read_bytes() + b"tamper")
    with pytest.raises(ValueError, match="bytes differ"):
        data.feature(rows[0]["sha256"])


def test_streaming_scaler_uses_valid_frames_not_missing_zeroes():
    a = dict(x=np.ones((3, 208)), mask=np.ones((3, 4), bool))
    b = dict(x=np.full((3, 208), 100.), mask=np.array([[1, 0, 0, 0]] * 3, bool))
    mean, sd, count = fit_scaler([a, b])
    assert mean[0] == pytest.approx(50.5) and mean[30] == pytest.approx(1.)
    assert count[0] == 6 and count[30] == 3


def test_feature_schema_rejects_dense_face_arrays_but_not_478_frames(tmp_path):
    n = 478
    p = tmp_path / "f.npz"
    arrays = dict(x=np.zeros((n, 208), np.float32), mask=np.ones((n, 4), np.uint8), observed=np.ones((n, 4), np.uint8),
                  interp=np.zeros((n, 2), np.uint8), t_ms=np.arange(n, dtype=float), src_t_ms=np.arange(n, dtype=float),
                  src_frame=np.arange(n), shoulder_width_m=np.array(.4), blend_names=np.array(["f"] * 52), meta=np.array("{}"))
    save_npz(p, **arrays)
    assert len(load_feature(p)["x"]) == 478
    save_npz(p, **arrays, face_mesh=np.zeros((n, 478, 3)))
    with pytest.raises(ValueError, match="Unexpected feature keys"):
        load_feature(p)


def test_buckets_keep_every_item_and_full_long_clip():
    rows = [dict(frames=n, bangla_norm="a") for n in (4, 100, 3, 7, 5)]
    groups = batches(rows, dict(frame_budget=12, physical_batch=3), torch.Generator().manual_seed(4))
    assert sorted(i for group in groups for i in group) == list(range(5))
    assert [1] in groups


@pytest.mark.parametrize("name", ["model_b", "attn_bigru", "progressive"])
def test_motion_families_backward_and_native_inference(name):
    torch.manual_seed(42)
    model = build_motion(name, 10, tiny_config())
    tokens = torch.tensor([[4, 5], [6, 0]])
    lengths = torch.tensor([4, 3])
    target = torch.randn(2, 4, 208)
    output, log_length, extra = model.training_output(tokens, lengths, target)
    loss = output.square().mean() + log_length.square().mean() + extra.get("counter_loss", 0)
    loss.backward()
    assert output.shape == target.shape and all(torch.isfinite(p.grad).all() for p in model.parameters() if p.grad is not None)
    result = model.infer(tokens, 8)
    assert len(result) == 2 and all(2 <= len(r["z"]) <= 8 for r in result)
    if name == "progressive":
        assert all(np.all(np.diff(r["counter"]) >= 0) for r in result)


def test_progressive_decoder_cannot_read_future_pose():
    model = Progressive(10, **tiny_config()["progressive"])
    model.eval()
    memory, pad, length = model.encode(torch.tensor([[4, 5]]))
    a = torch.randn(1, 5, 208)
    b = a.clone()
    b[:, 3:] += 100
    counters = torch.arange(5)[None].float() / 5
    with torch.no_grad():
        x, _ = model.decode(a, counters, memory, pad, length)
        y, _ = model.decode(b, counters, memory, pad, length)
    assert torch.allclose(x[:, :3], y[:, :3], atol=1e-5)


def test_duration_guard_does_not_use_a_reference_length():
    lengths, hits = lengths_from_log(torch.tensor([0., 100.]), 12)
    assert lengths.tolist() == [2, 12] and hits.tolist() == [False, True]
    with pytest.raises(ValueError, match="Nonfinite"):
        lengths_from_log(torch.tensor([float("nan")]), 12)


def test_metric_masks_native_derivatives_and_units():
    x = np.zeros((6, 208))
    x[:, 0] = np.arange(6) / 15
    m = np.ones((6, 4), bool)
    m[:, 1] = False
    result = motion_scores(x.copy(), x, m, 15)
    assert result["mpjpe_body_sw"] == 0 and result["mpjpe_lhand_mm"] is None
    assert result["velocity_body_ratio"] == pytest.approx(1) and result["duration_error_s"] == 0
    assert derivative_amount(np.zeros((4, 2, 3)), np.zeros(4, bool), 1, 15) is None
    ci = block_ci([1, 1, 8], ["same", "same", "other"], replicates=50, seed=4)
    assert ci["blocks"] == 2 and ci["items"] == 3 and ci["estimate"] == pytest.approx(10 / 3)


def test_copy_baseline_is_separate_and_identical_corpus_scores_are_actual():
    rows = [dict(index="1", gloss_norm="আমি যাই")]
    result = text_scores(rows, {"1": "আমি যাই।"})
    assert result["wer"] == 0 and result["chrf"] == pytest.approx(100)


def test_once_only_marker_and_final_preflight(tmp_path):
    from argparse import Namespace
    from bdsl.full.protocol import evaluate_final, exclusive_json
    p = tmp_path / "attempt.json"
    exclusive_json(p, {"state": "CONSUMED"})
    with pytest.raises(FileExistsError):
        exclusive_json(p, {"state": "RESET"})

    class NoRead:
        args = Namespace(confirm_final=False)

        def source(self, *a):
            raise AssertionError("No heldout/preflight data should be read")
    with pytest.raises(ValueError, match="explicit"):
        evaluate_final(NoRead())


def test_exact_reference_uses_train_and_validation_only_before_final(prepared):
    from bdsl.full.reference import exact_matches, retrieve
    ctx, _ = prepared
    ctx.args.pool = None
    assert retrieve(ctx, "আমি যাই।")["index"] == "1"
    assert retrieve(ctx, "আমি পড়ি")["split"] == "val"
    matches, pool = exact_matches(ctx, "সে যায়")          # only in the hidden test split
    assert matches == [] and pool == "train+val"
    assert retrieve(ctx, "unseen sentence")["status"] == "no_exact_match"


def test_continuous_checkpoint_resume_matches_uninterrupted(tmp_path, monkeypatch):
    from conftest import build_prepared, make_root
    from bdsl.full import training
    left_root, right_root = make_root(tmp_path / "left"), make_root(tmp_path / "right")
    left, _ = build_prepared(left_root, varied=False)
    right, _ = build_prepared(right_root, varied=False)
    left.args.max_steps = 1
    interrupted = training.train_seed(left, "model_b", 42, time.monotonic() + 60, "auto")
    assert interrupted["status"] == "interrupted"
    left.args.max_steps = None
    resumed = training.train_seed(left, "model_b", 42, time.monotonic() + 60, "auto")
    continuous = training.train_seed(right, "model_b", 42, time.monotonic() + 60, "auto")
    a = torch.load(Path(resumed["run_dir"]) / "last.pt", weights_only=True)
    b = torch.load(Path(continuous["run_dir"]) / "last.pt", weights_only=True)
    assert a["state"]["steps"] == b["state"]["steps"]
    assert all(torch.equal(a["model"][k], b["model"][k]) for k in a["model"])
