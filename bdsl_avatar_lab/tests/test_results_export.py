"""Dataset location checks, the one-time final-test record outside the workspace, the app's study
results view and the results export. SYNTHETIC workspaces only: no number here is a result."""
import hashlib
import json
import shutil
from pathlib import Path

import pytest

from conftest import REAL_ROOT


# ------------------------------------------------------------------ dataset checks
def test_dataset_check_counts_the_real_video_names(tmp_path, monkeypatch):
    from labpc import checks, pipeline
    names = ["0.mp4", "1.mp4", "784.mp4", "5460.mp4"]
    monkeypatch.setattr(pipeline, "expected_video_names", lambda s=None: names)
    folder = tmp_path / "raw_videos"
    folder.mkdir()
    for n in names[:3]:
        (folder / n).write_bytes(b"x")
    (folder / "README.md").write_text("info", encoding="utf-8")
    s = {"dataset": {"video_dir": str(folder)}}
    row = checks.check_dataset(s)
    assert row["status"] == "WARN" and "3 of 4 dataset videos" in row["detail"] and "5460.mp4" in row["fix"]
    (folder / "5460.mp4").write_bytes(b"x")
    assert checks.check_dataset(s)["status"] == "PASS"
    empty = tmp_path / "empty"
    (empty / "sub").mkdir(parents=True)
    (empty / "sub/0.mp4").write_bytes(b"x")
    row = checks.check_dataset({"dataset": {"video_dir": str(empty)}})
    assert row["status"] == "FAIL" and "1 in subfolders" in row["detail"]


def test_shipped_finalsheet_is_the_owner_confirmed_version_and_gives_the_tested_sentences(tmp_path):
    from labpc import checks
    from bdsl.settings import load_settings
    s = load_settings(REAL_ROOT)
    if not Path(s["dataset"]["source_workbook"]).is_file():
        pytest.skip("FinalSheet2.xlsx not present in this copy")
    assert checks.check_metadata(s)["status"] == "PASS"
    row = checks.check_sentences(s, REAL_ROOT)
    assert row["status"] == "PASS" and "3378 meanings -> 3378 different sentences" in row["detail"], row
    changed = tmp_path / "FinalSheet2.xlsx"
    shutil.copy(s["dataset"]["source_workbook"], changed)
    with changed.open("ab") as f:
        f.write(b"edited")
    s["dataset"]["source_workbook"] = str(changed)
    row = checks.check_metadata(s)
    assert row["status"] == "FAIL" and "owner-confirmed" in row["detail"] and "Do not edit" in row["fix"]
    assert checks.check_sentences(s, REAL_ROOT)["status"] == "SKIP"
    s["dataset"]["source_workbook"] = str(tmp_path / "missing.xlsx")
    assert checks.check_metadata(s)["status"] == "FAIL"


# ------------------------------------------------------------------ one-time final test record
def test_final_test_record_outside_the_workspace_refuses_a_second_attempt(tmp_path):
    from labpc import final_ledger
    ws_a, ws_b = tmp_path / "copy1/workspace", tmp_path / "copy2/workspace"
    final_ledger.refuse_if_used(ws_a)                       # nothing recorded yet: allowed
    ticket = {"attempt_id": "a1b2", "created_utc": "2026-12-20T10:00:00+00:00", "freeze_hash": "f" * 64,
              "fingerprints": {"data_hash": "d" * 64}}
    path = final_ledger.record(ticket, ws_a)
    assert json.loads(path.read_text(encoding="utf-8"))["workspace"] == str(ws_a.resolve())
    with pytest.raises(RuntimeError, match="already used on this PC .*a1b2"):
        final_ledger.refuse_if_used(ws_b)                   # a new copy of bdsl_avatar_lab / a new workspace
    with pytest.raises(FileExistsError):
        final_ledger.record(ticket, ws_b)                   # a record is never overwritten
    assert [a["attempt_id"] for a in final_ledger.attempts()] == ["a1b2"]


def test_workspace_record_alone_also_refuses(tmp_path):
    from labpc import final_ledger
    ws = tmp_path / "workspace"
    (ws / "final_attempts").mkdir(parents=True)
    (ws / "final_attempts/abc.json").write_text("{}", encoding="utf-8")
    with pytest.raises(RuntimeError, match="already used for this workspace"):
        final_ledger.refuse_if_used(ws)


def test_tests_never_touch_the_real_home_folder_record():
    from labpc import final_ledger
    assert Path.home() / ".local" not in final_ledger.ledger_dir().parents


# ------------------------------------------------------------------ study results
def _fake_eval(ws: Path, split: str):
    folder = ws / f"eval/{split}"
    (folder / "figures").mkdir(parents=True, exist_ok=True)
    rows = ["model,metric,seed_count,seed_sd,estimate,low,high,blocks,items,replicates,confidence,unit"]
    for model, value in (("B0", 0.30), ("B1", 0.28), ("model_b_oracle", 0.21), ("model_b_e2e", 0.22)):
        rows.append(f"{model},mpjpe_body_sw,3,0.01,{value:.2f},{value - .02:.2f},{value + .02:.2f},10,20,20,95,item")
    (folder / "comparison.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    (folder / "text_by_type.csv").write_text(
        "model,seed,subset,input_origin,unit,wer,bleu4,chrf\n"
        "copy,,overall,synthetic,unique normalized gloss,40.0,30.0,50.0\n"
        "model_a,42,overall,synthetic,unique normalized gloss,20.0,55.0,70.0\n"
        "model_a,42,overall,synthetic,original row weighted,21.0,54.0,69.0\n", encoding="utf-8")
    (folder / "figures/mpjpe_body_sw.png").write_bytes(b"\x89PNG fake")
    (folder / "figures/learning_model_b_seed42_20261216T124246+0000_21d357.png").write_bytes(b"\x89PNG curve")
    name = "VALIDATION" if split == "val" else "FINAL_TEST"
    (ws / "reports").mkdir(parents=True, exist_ok=True)
    (ws / f"reports/{name}_SUMMARY.md").write_text(f"# {name}\n", encoding="utf-8")
    (ws / f"reports/{name}_SUMMARY.json").write_text(json.dumps({"partial": split == "val", "missing": ["progressive:44"] if split == "val" else []}), encoding="utf-8")


def test_results_show_validation_and_hide_the_test_until_the_final_test(prepared):
    from labpc import results
    ctx, _ = prepared
    r = results.collect(ctx)
    assert not r["validation"]["available"] and "No validation report" in r["validation"]["reason"]
    assert not r["final_test"]["available"] and "one-time" in r["final_test"]["reason"]
    assert r["training"][0]["status"] == "not started"
    _fake_eval(ctx.out, "val")
    _fake_eval(ctx.out, "test")                              # files exist, but the final test is not COMPLETE
    r = results.collect(ctx)
    v = r["validation"]
    assert v["available"] and v["partial"] and v["missing_runs"] == ["progressive:44"]
    assert [m["key"] for m in v["models"]] == ["B0", "B1", "model_b_oracle", "model_b_e2e"]
    body = next(m for m in v["motion"] if m["metric"] == "mpjpe_body_sw")
    assert body["values"]["model_b_oracle"] == {"estimate": 0.21, "low": 0.19, "high": 0.23, "seed_sd": 0.01}
    assert [t["model"] for t in v["text"]] == ["copy", "model_a"]          # only unique-gloss rows
    assert v["figures"] == ["learning_model_b_seed42_20261216T124246+0000_21d357.png", "mpjpe_body_sw.png"]
    assert not r["final_test"]["available"]
    assert results.figure_path(ctx.out, "val", "mpjpe_body_sw.png") is not None
    assert results.figure_path(ctx.out, "test", "mpjpe_body_sw.png") is None
    assert results.figure_path(ctx.out, "val", "../../config.png") is None
    (ctx.out / "state").mkdir(parents=True, exist_ok=True)
    (ctx.out / "state/FINAL_TEST_STATE.json").write_text(json.dumps({"state": "COMPLETE"}), encoding="utf-8")
    r = results.collect(ctx)
    assert r["final_test"]["available"] and not r["final_test"]["partial"]
    assert results.figure_path(ctx.out, "test", "mpjpe_body_sw.png") is not None


def test_server_serves_results_and_only_allowed_figures(prepared):
    import threading
    import urllib.error
    import urllib.request
    from labpc.server import App, make_server
    ctx, _ = prepared
    _fake_eval(ctx.out, "val")
    _fake_eval(ctx.out, "test")
    app = App(port=0, host="127.0.0.1")
    app.web, app.vrm = REAL_ROOT / "web", REAL_ROOT / "assets/avatar/Base_Female.vrm"
    server = make_server(app)
    app.port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{app.port}"

    def get(path):
        try:
            with urllib.request.urlopen(base + path, timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()
    try:
        code, body = get("/api/results")
        data = json.loads(body)
        assert code == 200 and data["validation"]["available"] and not data["final_test"]["available"]
        assert get("/media/figure/val/mpjpe_body_sw.png") == (200, b"\x89PNG fake")
        # learning-curve names hold "+0000"; the browser sends it as %2B
        assert get("/media/figure/val/learning_model_b_seed42_20261216T124246%2B0000_21d357.png") == (200, b"\x89PNG curve")
        assert get("/media/figure/test/mpjpe_body_sw.png")[0] == 404     # before the final test
        assert get("/media/figure/val/..%2F..%2Fcomparison.png")[0] == 404
        assert get("/media/figure/val/%2E%2E%2F%2E%2E%2Freports%2FVALIDATION_SUMMARY.png")[0] == 404
        page = get("/")[1].decode("utf-8")
        assert 'id="results-body"' in page and "Study results" in page
    finally:
        server.shutdown()
        server.server_close()


# ------------------------------------------------------------------ export
def test_export_copies_results_and_evidence_with_checksums(prepared):
    from labpc import export, final_ledger
    ctx, _ = prepared
    ws = ctx.out
    _fake_eval(ws, "val")
    (ws / "eval/val/predictions/B0/seednone").mkdir(parents=True)
    (ws / "eval/val/predictions/B0/seednone/7.npz").write_bytes(b"large motion file")
    run = ws / "runs/model_b/seed42/run1"
    run.mkdir(parents=True)
    for name, data in (("best.pt", b"best"), ("last.pt", b"last"), ("curves.csv", b"epoch\n1\n"),
                       ("run.json", json.dumps({"status": "completed"}).encode())):
        (run / name).write_bytes(data)
    (ws / "logs").mkdir(exist_ok=True)
    (ws / "logs/train_1.log").write_text("epoch 1\n", encoding="utf-8")
    (ws / "logs/train.pid").write_text("123", encoding="utf-8")
    final_ledger.record({"attempt_id": "t1", "created_utc": "2026-12-20T10:00:00+00:00"}, ws)
    result = export.run()
    out = Path(result["folder"])
    assert result["status"] == "PASS" and out.parent == ws / "exports"
    assert (out / "runs/model_b/seed42/run1/best.pt").read_bytes() == b"best"
    assert not (out / "runs/model_b/seed42/run1/last.pt").exists()
    assert (out / "eval/val/comparison.csv").exists() and (out / "reports/VALIDATION_SUMMARY.md").exists()
    assert (out / "final_attempts/this_pc_record/t1.json").exists()
    assert (out / "data/DATA_FREEZE.json").exists() and (out / "settings").is_dir()
    assert not list(out.rglob("*.npz")) and not list(out.rglob("*.pid"))
    assert not (out / "features").exists()
    lines = (out / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    assert len(lines) == result["files"]
    for line in lines:
        digest, rel = line.split("  ", 1)
        assert hashlib.sha256((out / rel).read_bytes()).hexdigest() == digest
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "Validation report | present" in readme and "One-time final test | not run" in readme
    assert (Path(export.run(with_last=True)["folder"]) / "runs/model_b/seed42/run1/last.pt").exists()


def test_status_shows_the_pc_record_and_suggests_the_export(prepared):
    from labpc import final_ledger, status
    ctx, _ = prepared
    o = status.collect()
    assert o["evaluation"]["final test on this PC"] == "not used" and o["evaluation"]["results export"] == "not done"
    final_ledger.record({"attempt_id": "z9", "created_utc": "2026-12-21T09:00:00+00:00"}, ctx.out)
    assert status.collect()["evaluation"]["final test on this PC"].startswith("USED 2026-12-21")


def test_new_launcher_and_guides_exist():
    text = (REAL_ROOT / "export_results.sh").read_text(encoding="utf-8")
    assert text.startswith("#!/usr/bin/env bash\n") and "run_logged export export" in text
    for doc in ("docs/MANUAL_SETUP_GUIDE.md", "docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md", "docs/TROUBLESHOOTING.md",
                "data/raw_videos/README.md", "data/metadata/README.md", "config/prior_exposure.yaml"):
        assert (REAL_ROOT / doc).is_file(), doc


def test_nothing_outside_junk_points_into_the_junk_folder():
    """Files moved to old_unused_files may be deleted, so no program, script or guide may need them."""
    import re
    moved = re.compile(r"UBUNTU_GUIDE|LAB_PC_EXECUTION_GUIDE|KAGGLE_400_REFERENCE|research_reference/|"
                       r"FinalSheet2_paired|paired_split\.csv|manual_review_sample|agent/[A-Z_]+\.md|Keggel 400|"
                       r"CONFIGURATION\.md|LIMITATIONS\.md|OPTIONAL_HUMAN_EVALUATION|PREPROCESSING_AND_MEDIAPIPE|"
                       r"TRAINING_AND_EVALUATION\.md|docs/VERIFICATION\.md|docs/CHANGES_FROM_MAIN|docs/COPIED_FROM_MAIN")
    # The research modules keep supporting a paired workbook / reference split given to them directly;
    # these tests exercise that with their own synthetic files, and settings.py names the defaults.
    allowed = {"src/bdsl/CHANGES_FROM_MAIN.md", "src/bdsl/COPIED_FROM_MAIN.json", "tests/test_results_export.py", ".gitignore",
               "COPY_CHECK.sha256", "src/bdsl/settings.py", "tests/test_dataset_pipeline.py", "tests/test_lab_pipeline.py"}
    bad = []
    for p in REAL_ROOT.rglob("*"):
        rel = p.relative_to(REAL_ROOT).as_posix()
        if (not p.is_file() or rel.split("/")[0] in ("old_unused_files", "kaggle400_run1_reference", ".venv", "workspace")
                or "__pycache__" in rel or p.suffix not in (".py", ".sh", ".md", ".yaml", ".txt", ".js", ".html", ".json")
                or rel in allowed):
            continue
        if moved.search(p.read_text(encoding="utf-8", errors="replace")):
            bad.append(rel)
    assert not bad, bad
