"""Shared SYNTHETIC fixtures. Nothing here is real data or a research result.

`lab_project` builds a throw-away bdsl_avatar_lab root (pyproject marker + config files) in a temp folder and
points BDSL_LAB_ROOT at it, so the code under test never touches the real workspace.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest
import yaml

REAL_ROOT = Path(__file__).resolve().parents[1]

SENTENCES = [  # (split, gloss, bangla) - small synthetic vocabulary
    ("train", "আমি যাই", "আমি যাই।"), ("train", "তুমি খাও", "তুমি খাও।"), ("train", "আমি খাই", "আমি খাই।"),
    ("train", "সে পড়ে", "সে পড়ে।"), ("train", "তুমি যাও", "তুমি যাও।"), ("train", "সে খায়", "সে খায়।"),
    ("val", "আমি পড়ি", "আমি পড়ি।"), ("val", "তুমি পড়ো", "তুমি পড়ো।"), ("test", "সে যায়", "সে যায়।")]


def tiny_config():
    common = dict(d=8, heads=2, enc_layers=1, dec_layers=1, ff=16, dropout=0.0)
    return dict(schema="full_v1", seeds=[42, 43, 44], fps=15, max_gap=5, max_source_tokens=64, max_output_tokens=8,
                max_seconds=2, frame_budget=32, physical_batch=2, effective_batch=2,
                epochs=1, patience=2, learning_rate=.001, weight_decay=0., clip_grad=1.,
                checkpoint_steps=1, session_seconds=60, teacher_forcing_start=1., teacher_forcing_end=1.,
                loss=dict(hand_weight=2., lambda_vel=.5, lambda_len=.1, lambda_counter=1.),
                selection=dict(position=1., velocity=.5, log_duration=.1),
                model_a=dict(emb=8, enc_hidden=4, dec_hidden=8, attn=4, dropout=0.),
                model_b=common.copy(), progressive=common.copy(),
                attn_bigru=dict(hidden=4, layers=1, dec_hidden=8, attention=4, dropout=0.),
                bootstrap=dict(replicates=20, confidence=95, seed=17),
                render=dict(width=480, height=540, fps=30, smooth=dict(min_cutoff=1.0, beta=0.3, d_cutoff=1.0)))


def make_root(tmp_path: Path, **settings_override) -> Path:
    root = tmp_path / "lab"
    (root / "config").mkdir(parents=True)
    (root / "pyproject.toml").write_text('[project]\nname = "bdsl-lab-pc"\n', encoding="utf-8")
    (root / "config/study.yaml").write_text(yaml.safe_dump(tiny_config()), encoding="utf-8")
    settings = {"dataset": {"video_dir": str(tmp_path / "videos"), "reference_dir": "data/research_reference"},
                "workspace_dir": "workspace",
                "hardware": {"device": "cpu", "extract_workers": 2, "manifest_workers": 2, "physical_batch": 2,
                             "frame_budget": 32, "validation_batch": 2},
                "training": {"seeds": [42]}, "app": {"device": "cpu", "port": 8799, "open_browser": False}}
    for k, v in settings_override.items():
        settings.setdefault(k, {}).update(v) if isinstance(v, dict) else settings.__setitem__(k, v)
    (root / "config/lab_pc.yaml").write_text(yaml.safe_dump(settings, allow_unicode=True), encoding="utf-8")
    (root / "config/extraction.yaml").write_text((REAL_ROOT / "config/extraction.yaml").read_text(encoding="utf-8"),
                                                 encoding="utf-8")
    return root


@pytest.fixture(autouse=True)
def _private_final_ledger(tmp_path_factory, monkeypatch):
    """Never let a test write the real home-folder record of the one-time final test."""
    monkeypatch.setenv("BDSL_FINAL_LEDGER_DIR", str(tmp_path_factory.mktemp("final_ledger")))


@pytest.fixture
def lab_root(tmp_path, monkeypatch):
    root = make_root(tmp_path)
    monkeypatch.setenv("BDSL_LAB_ROOT", str(root))
    monkeypatch.delenv("BDSL_VIDEO_DIR", raising=False)
    monkeypatch.delenv("BDSL_WORKSPACE", raising=False)
    monkeypatch.delenv("BDSL_LAB_CONFIG", raising=False)
    return root


def build_prepared(root: Path, varied=True):
    """A synthetic, frozen and preprocessed workspace (features made of simple patterns)."""
    from argparse import Namespace
    from labpc.demo import BLENDSHAPES
    from bdsl.full.common import Context, save_json, write_csv
    from bdsl.full.features import preprocess, save_npz
    from bdsl.io import sha256_file, sha256_text_canonical
    ctx = Context(Namespace(project_root=root, work_dir=None, input_dir=None, config=None, lab_config=None,
                            device="cpu", seeds=[42], resume="auto", session_seconds=60, max_steps=None, overfit=0))
    rows = []
    for i, (split, gloss, bangla) in enumerate(SENTENCES, 1):
        sha = f"{i:064x}"
        n = 6 + i
        t = np.arange(n)[:, None] / n
        x = (np.sin(2 * np.pi * (t + i / 7) + np.arange(208)[None] / 50) * (0.2 + 0.05 * i) if varied
             else np.full((n, 208), i / 10)).astype(np.float32)
        x[:, 153:205] = np.clip(x[:, 153:205], 0, 1)
        file = ctx.path(f"features/by_sha/{sha}.npz")
        save_npz(file, x=x, mask=np.ones((n, 4), np.uint8), observed=np.ones((n, 4), np.uint8),
                 interp=np.zeros((n, 2), np.uint8), t_ms=np.arange(n) * 1000 / 15, src_t_ms=np.arange(n) * 1000 / 15,
                 src_frame=np.arange(n), shoulder_width_m=np.array(.4), blend_names=np.array(BLENDSHAPES),
                 meta=np.array(json.dumps({"source_sha256": sha, "feature_version": "fixture"})))
        rows.append(dict(index=str(i), canonical_index=str(i), sha256=sha, split=split, block_id=f"b{i}",
                         model_a_rep=True, gloss=gloss, bangla=bangla, gloss_norm=gloss, bangla_norm=bangla.rstrip("।"),
                         sentence_type="same_as_gloss", frames=n, feature_sha256=sha256_file(file),
                         video_relpath=f"{i}.mp4"))
    files = {}
    for split in ("train", "val", "test"):
        name = f"data/{split}.csv"
        write_csv(ctx.path(name), [r for r in rows if r["split"] == split], list(rows[0]))
        files[name] = sha256_text_canonical(ctx.path(name))
    write_csv(ctx.path("data/features.csv"), [{"sha256": r["sha256"], "index": r["index"], "feature_sha256": r["feature_sha256"],
                                               "frames": r["frames"], "feature_version": "fixture"} for r in rows])
    save_json(ctx.path("data/DATA_FREEZE.json"), dict(status="READY", files=files, data_hash="d" * 64, split_hash="b" * 64,
                                                      feature_hash="f" * 64, annotation_hash="a" * 64))
    preprocess(ctx)
    return ctx, rows


@pytest.fixture
def prepared(lab_root):
    return build_prepared(lab_root)
