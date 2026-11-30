"""P01 regression checks. Fixtures are synthetic; these are not research results."""
import csv
import hashlib
import json
import zipfile

import pytest

from bdsl.full.foundation import (SNAPSHOT_MANIFEST, allowed_source_name, finalize_outputs,
                                  fingerprint, snapshot_code, verify_snapshot)
from bdsl.full.registry import HASH_FIELDS, upsert_seed_run
from bdsl.provenance import DirtyCodeError, append_registry, result_run_policy
from bdsl.retrieval import unrelated_pool


def _rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def test_transport_and_content_fingerprints_do_not_confuse_changes(tmp_path):
    a, b, changed = [tmp_path / f"{s}.csv" for s in ("lf", "crlf", "edit")]
    a.write_bytes(b"index,gloss\n1,hello\n")
    b.write_bytes(b"\xef\xbb\xbfindex,gloss\r\n1,hello\r\n")
    changed.write_bytes(b"index,gloss\n1,bye\n")
    f, g, h = [fingerprint(p, text=True) for p in (a, b, changed)]
    assert f["transport_sha256"] != g["transport_sha256"]
    assert f["content_sha256"] == g["content_sha256"] != h["content_sha256"]
    assert b.read_bytes().startswith(b"\xef\xbb\xbf")  # hashing did not rewrite the input


def test_names_policy_does_not_reinstate_dirty_or_review_gate():
    dirty = {"source": "git", "commit": "a" * 40, "dirty": True, "dirty_files": [" M x.py"]}
    assert result_run_policy(dirty, False, label_source="finalsheet2_names") == (True, "")
    assert dirty["dirty"] is True
    assert result_run_policy(dirty, True, label_source="finalsheet2_names") == (False, "NFP_")
    with pytest.raises(DirtyCodeError):
        result_run_policy(dirty, False)  # distinguish the historical adapter
    with pytest.raises(ValueError):
        result_run_policy(dirty, False, label_source="invented")


@pytest.mark.parametrize("name", [
    "work/secret.py", "dataset/a.csv", "shared/models/model.pt", "src/bdsl/../secret.py",
    "/src/bdsl/a.py", "src\\bdsl\\a.py", "src/bdsl/.env", "src/bdsl/a.npz",
    "src/bdsl/__pycache__/a.py", "versions/k400/outputs/a.py",
])
def test_snapshot_denies_non_source_and_path_traversal(name):
    assert not allowed_source_name(name)


def _source_fixture(tmp_path):
    root = tmp_path / "project"
    for rel, data in {
        "pyproject.toml": b'[project]\nname = "bdsl"\n',
        "src/bdsl/x.py": b"value = 2\r\n",  # uncommitted bytes must be retained exactly
        "tests/test_x.py": b"def test_x(): pass\n",
        "configs/base.yaml": b"a: 1\n",
        "work/secret.py": b"SECRET\n",
        "dataset/raw.mp4": b"VIDEO",
        "shared/models/m.pt": b"MODEL",
    }.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return root


def test_snapshot_uses_working_source_bytes_not_head_and_detects_tampering(tmp_path, monkeypatch):
    import bdsl.full.foundation as foundation

    monkeypatch.setattr(foundation, "code_provenance", lambda root: {
        "source": "git", "commit": "c" * 40, "dirty": True, "dirty_files": [" M src/bdsl/x.py"]})
    root = _source_fixture(tmp_path)
    path = tmp_path / "export" / "source.zip"
    receipt = snapshot_code(root, path)
    report = verify_snapshot(path, receipt)
    assert report["status"] == "PASS" and report["code"]["dirty"] is True
    with zipfile.ZipFile(path) as z:
        assert z.read("src/bdsl/x.py") == b"value = 2\r\n"
        assert set(z.namelist()) == {"pyproject.toml", "src/bdsl/x.py", "tests/test_x.py",
                                     "configs/base.yaml", SNAPSHOT_MANIFEST}
        files = {name: z.read(name) for name in z.namelist()}
    with pytest.raises(FileExistsError):
        snapshot_code(root, path)
    broken = tmp_path / "tampered.zip"
    files["src/bdsl/x.py"] = b"value = 999\n"
    with zipfile.ZipFile(broken, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    with pytest.raises(ValueError, match="hash"):
        verify_snapshot(broken)
    with pytest.raises(ValueError, match="transport"):
        verify_snapshot(broken, receipt)
    assert (root / "dataset/raw.mp4").read_bytes() == b"VIDEO"


def test_snapshot_content_digest_survives_only_line_ending_transport_changes(tmp_path, monkeypatch):
    import bdsl.full.foundation as foundation

    monkeypatch.setattr(foundation, "code_provenance", lambda root: {"dirty": True, "source": "unknown"})
    root = _source_fixture(tmp_path)
    first = snapshot_code(root, tmp_path / "one.zip")
    (root / "src/bdsl/x.py").write_bytes(b"value = 2\n")
    second = snapshot_code(root, tmp_path / "two.zip")
    assert first["snapshot_sha256"] != second["snapshot_sha256"]
    assert first["code_content_sha256"] == second["code_content_sha256"]


def test_explicit_cli_root_overrides_stale_legacy_environment(tmp_path, monkeypatch):
    from bdsl.full.__main__ import main

    root = _source_fixture(tmp_path)
    monkeypatch.setenv("BDSL_PROJECT_ROOT", str(tmp_path / "missing-old-root"))
    output = tmp_path / "cli.zip"
    assert main(["snapshot-code", "--project-root", str(root), "--out", str(output)]) == 0
    assert output.is_file()


def _record(seed=42, **changes):
    return {"run_id": "unit-run", "model": "unit-model", "seed": seed, "status": "running",
            **{k: "a" * 64 for k in HASH_FIELDS}, "code_snapshot_sha256": "b" * 64,
            "git_commit": "", "dirty": True, "metrics": {}, **changes}


def test_registry_keeps_report_rows_unknown_columns_and_each_seed(tmp_path):
    path = tmp_path / "registry.csv"
    path.write_text("run_id,model,seed,status,owner_extra\nreport,documentation_only,,PDF_COMPLETE,keep\n",
                    encoding="utf-8")
    upsert_seed_run(path, _record(42))
    upsert_seed_run(path, _record(43))
    upsert_seed_run(path, _record(42, status="interrupted", notes="checkpoint retained"))
    upsert_seed_run(path, {"run_id": "unit-run", "model": "unit-model", "seed": "042", "status": "running"})
    rows = _rows(path)
    assert len(rows) == 3 and rows[0]["owner_extra"] == "keep"
    assert sorted(r["seed"] for r in rows if r["model"] == "unit-model") == ["42", "43"]
    assert next(r for r in rows if r["seed"] == "42")["notes"] == "checkpoint retained"
    append_registry(path, {"run_id": "other", "model": "legacy", "seeds": "[1, 2]", "status": "complete"})
    assert len(_rows(path)) == 4 and _rows(path)[0]["owner_extra"] == "keep"


def test_registry_rejects_changed_resume_fingerprints_and_terminal_restart(tmp_path):
    path = tmp_path / "registry.csv"
    upsert_seed_run(path, _record())
    before = path.read_bytes()
    with pytest.raises(ValueError, match="fingerprint changed"):
        upsert_seed_run(path, _record(data_hash="c" * 64))
    assert path.read_bytes() == before
    upsert_seed_run(path, _record(status="completed"))
    with pytest.raises(ValueError, match="Illegal status transition"):
        upsert_seed_run(path, _record(status="running"))
    with pytest.raises(ValueError, match="one integer"):
        upsert_seed_run(path, _record(seed=[42, 43]))


def test_failure_before_data_preflight_is_recordable_without_fake_hashes(tmp_path):
    path = tmp_path / "registry.csv"
    upsert_seed_run(path, {"run_id": "failed-env", "model": "unit", "seed": 42,
                          "status": "failed", "notes": "input not available"})
    assert _rows(path)[0]["data_hash"] == ""
    with pytest.raises(ValueError, match="SHA-256"):
        upsert_seed_run(path, {"run_id": "missing", "model": "unit", "seed": 42, "status": "running"})


def test_empty_safe_pool_never_reintroduces_self_copy_or_segment_partner():
    query = {"index": 1, "sha256": "hash-a", "link_group": 0, "block_id": "b1"}
    candidates = [
        query,
        {"index": 2, "sha256": "hash-a", "link_group": -1},
        {"index": 3, "sha256": "hash-b", "link_group": 0},
        {"index": 4, "sha256": "hash-c", "link_group": -1, "block_id": "b1"},
    ]
    assert unrelated_pool(query, candidates) == []
    safe = {"index": 5, "sha256": "hash-d", "link_group": -1, "block_id": "b2"}
    assert unrelated_pool(query, [*candidates, safe]) == [safe]
    assert unrelated_pool({"index": 9}, [{"index": 1}]) == [{"index": 1}]
    assert unrelated_pool({"index": 9}, [{"index": 1, "split": "val"}]) == []
    assert unrelated_pool({"index": 9, "link_group": "0"}, [candidates[2]]) == []


def test_unavailable_training_baseline_reports_zero_coverage_without_fabricated_motion():
    import numpy as np
    from bdsl.features.normalize import N_FEAT, Standardizer
    from bdsl.models.train_gloss2motion import b1_pool, evaluate_all

    assert b1_pool({"index": 1, "sha256": "x"}, [{"index": 2, "sha256": "x"}]) == []
    item = {"index": 1, "z": np.zeros((3, N_FEAT), np.float32), "mask": np.ones((3, 4), bool)}
    std = Standardizer(np.zeros(N_FEAT), np.ones(N_FEAT))
    metrics, rows = evaluate_all({"val": [item]}, {}, std, 15, allow_unavailable=True)
    assert metrics["val"]["n"] == 0 and metrics["val"]["coverage"] == 0
    assert metrics["val"]["unavailable_indices"] == [1]
    for key in ("mpjpe_body", "mpjpe_lhand", "mpjpe_rhand", "mpjpe_face", "dtw_body", "duration_err_s"):
        assert np.isnan(metrics["val"][key])
    assert np.isnan(rows[1]["mpjpe_body"])
    with pytest.raises(KeyError):
        evaluate_all({"val": [item]}, {}, std, 15)


def test_evaluator_has_no_motion_or_source_for_unavailable_retrieval():
    import numpy as np
    from bdsl.eval.kaggle400_eval import _baselines
    from bdsl.features.normalize import N_FEAT, Standardizer

    x = np.zeros((4, N_FEAT), np.float32)
    item = {"index": 1, "gloss": ["unit"], "x": x, "mask": np.ones((4, 4), bool), "sha256": "same"}
    twin = {**item, "index": 2}
    std = Standardizer(np.zeros(N_FEAT), np.ones(N_FEAT))
    out = _baselines({"features": {"fps": 15}}, std, [item], [twin])
    assert out["B1"]["raw"] == {} and out["B1"]["source"][1] is None
    assert np.isnan(out["B1"]["items"][1]["mpjpe_body"])


def test_final_event_is_already_in_the_hashed_state(tmp_path):
    (tmp_path / "metrics.json").write_text('{"fixture": true}\n', encoding="utf-8")
    manifest = finalize_outputs(tmp_path, {"status": "finished", "kind": "unit-test"})
    rows = _rows(manifest)
    state = json.loads((tmp_path / "STATE.json").read_text(encoding="utf-8"))
    assert state["events"][-1]["status"] == "finished"
    assert "OUTPUT_MANIFEST.csv" not in {r["path"] for r in rows}
    for row in rows:
        assert hashlib.sha256((tmp_path / row["path"]).read_bytes()).hexdigest() == row["sha256"]


def test_k400_finish_hashes_its_final_state(tmp_path):
    from k400.setup import Setup

    setup = Setup.__new__(Setup)
    setup.state_root = tmp_path
    setup.notebook = "unit-fixture"
    setup.code_version = {"commit": "c" * 40}
    setup.kaggle = False
    setup.finish()
    rows = _rows(tmp_path / "OUTPUT_HASHES.csv")
    state = json.loads((tmp_path / "STATE.json").read_text(encoding="utf-8"))
    assert state["runs"][-1]["status"] == "finished"
    assert next(r for r in rows if r["path"] == "STATE.json")["sha256"] == hashlib.sha256(
        (tmp_path / "STATE.json").read_bytes()).hexdigest()
