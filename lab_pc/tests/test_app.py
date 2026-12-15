"""The local app: engine (text -> gloss -> motions), labelling, input handling and the HTTP server.
Models here are tiny and trained for one epoch on SYNTHETIC features: they test the plumbing only."""
import json
import threading
import urllib.error
import urllib.request

import numpy as np
import pytest

from conftest import REAL_ROOT


@pytest.fixture
def trained(prepared):
    from bdsl.full import training
    ctx, rows = prepared
    for name in ("model_a", "model_b", "attn_bigru", "progressive"):
        assert training.train_seed(ctx, name, 42, float("inf"), "auto")["status"] == "completed"
    return ctx, rows


def test_demo_motion_is_labelled_and_retargets_cleanly():
    from labpc.demo import demo_motion
    d = demo_motion(15.0, {"min_cutoff": 1.0, "beta": 0.3, "d_cutoff": 1.0})
    assert d["kind"] == "demo" and "not sign language" in d["badge"].lower() and d["motion"]["meta"]["not_model_output"]
    assert d["motion"]["n_frames"] == 90 and d["roundtrip_deg"]["body"]["mean_deg"] < 1.0
    assert max(d["motion"]["hand_weight"]["left"]) == 0          # no invented hand shapes


def test_engine_without_prepared_data_offers_demo_only(lab_root):
    from labpc.inference import Engine, InputError
    engine = Engine()
    status = engine.status()
    assert not status["data_ready"] and "demo" in status["problems"][0].lower()
    with pytest.raises(InputError, match="not available yet"):
        engine.generate("আমি যাই")


def test_engine_with_data_but_no_models_shows_reference_only(prepared):
    from labpc.inference import Engine
    result = Engine().generate("আমি যাই।")
    assert result["status"] == "no_model" and result["models"] == []
    assert result["reference"]["status"] == "exact" and result["reference"]["motion"]["meta"]["kind"] == "reference"


def test_generate_runs_all_three_families_and_labels_everything(trained):
    from labpc.inference import Engine
    engine = Engine()
    status = engine.status()
    assert all(m["loaded"] for m in status["models"].values())
    r = engine.generate("আমি যাই।")
    assert r["status"] == "ok" and r["gloss"]["tokens"]
    assert [m["name"] for m in r["models"]] == ["model_b", "attn_bigru", "progressive"]
    for m in r["models"]:
        assert m["available"] and m["kind"] == "model" and m["motion"]["meta"]["kind"] == "model"
        assert m["frames"] == m["motion"]["n_frames"] >= 2
        assert np.isfinite(np.asarray(m["motion"]["local_quat_canonical_rest"]["head"], float)).all()
    assert r["reference"]["status"] == "exact" and r["reference"]["index"] == "1"
    assert (engine.ctx.out / "app_outputs").is_dir()


def test_unknown_words_continue_and_are_flagged_all_unknown_is_refused(trained):
    from labpc.inference import Engine, InputError
    engine = Engine()
    r = engine.generate("আমি ঢাকায় যাই")
    assert r["status"] == "ok" and r["input"]["unknown"] == ["ঢাকায়"] and "not signed" in r["notices"][0]
    r = engine.generate("ঢাকায় ঝড়")
    assert r["status"] == "not_translatable" and r["models"] == [] and r["gloss"] is None
    r = engine.generate("যাই")                                   # single word: no warning
    assert r["status"] == "ok" and not any("single" in n.lower() for n in r["notices"])
    for bad, message in (("", "Bangla word"), ("hello", "text in Bangla"), ("।।", "Bangla word"), ("আ" * 600, "shorten")):
        with pytest.raises(InputError, match=message):
            engine.generate(bad)


def test_test_split_reference_and_video_stay_hidden_before_final(trained, tmp_path):
    from labpc.inference import Engine
    engine = Engine()
    r = engine.generate("সে যায়")                                # this sentence exists only in the test split
    assert r["reference"]["status"] == "none" and r["reference"]["pool"] != "all"   # test split not searched
    videos = tmp_path / "videos"
    videos.mkdir(exist_ok=True)
    for i in (1, 9):
        (videos / f"{i}.mp4").write_bytes(b"fake video bytes")
    assert engine.allowed_video("1") is not None                 # train reference
    assert engine.allowed_video("9") is None                     # test video: hidden
    assert engine.allowed_video("../1") is None


def _serve(monkeypatch):
    from labpc.server import App, make_server
    app = App(port=0, host="127.0.0.1")
    app.web = REAL_ROOT / "web"
    app.vrm = REAL_ROOT / "assets/avatar/Base_Female.vrm"
    server = make_server(app)
    app.port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return app, server, f"http://127.0.0.1:{app.port}"


def _req(url, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data is not None else "GET",
                                 headers={"Content-Type": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def test_server_routes_security_and_ranges(trained, tmp_path, monkeypatch):
    app, server, base = _serve(monkeypatch)
    try:
        code, page, _ = _req(base + "/")
        assert code == 200 and b'type="importmap"' in page and b"<!--IMPORTMAP-->" not in page
        assert _req(base + "/app/app.js")[0] == 200 and _req(base + "/avatar/vrm_panel.js")[0] == 200
        assert _req(base + "/app/../../config/lab_pc.yaml")[0] == 404
        assert _req(base + "/avatar/..%2F..%2Fconfig%2Flab_pc.yaml")[0] == 404
        code, body, _ = _req(base + "/api/status")
        assert code == 200 and json.loads(body)["data_ready"]
        code, body, _ = _req(base + "/api/generate", {"text": "আমি যাই।"}, {"Origin": base})
        assert code == 200 and json.loads(body)["status"] == "ok"
        assert _req(base + "/api/generate", {"text": "আমি যাই।"}, {"Origin": "http://evil.example"})[0] == 403
        assert _req(base + "/api/generate", {"text": "hello"})[0] == 400
        assert _req(base + "/api/status", headers={"Host": "attacker.example"})[0] == 403
        code, body, _ = _req(base + "/api/demo")
        assert code == 200 and json.loads(body)["kind"] == "demo"
        videos = tmp_path / "videos"
        videos.mkdir(exist_ok=True)
        (videos / "1.mp4").write_bytes(bytes(range(256)) * 8)
        code, chunk, headers = _req(base + "/media/video/1.mp4", headers={"Range": "bytes=10-19"})
        assert code == 206 and chunk == bytes(range(10, 20)) and headers["Content-Range"] == "bytes 10-19/2048"
        assert _req(base + "/media/video/1.mp4", headers={"Range": "bytes=5000-6000"})[0] == 416
        assert _req(base + "/media/video/9.mp4")[0] == 404
    finally:
        server.shutdown()
        server.server_close()


def test_app_files_have_no_side_effect_imports_and_label_every_kind():
    panel = (REAL_ROOT / "web/avatar/vrm_panel.js").read_text(encoding="utf-8")
    assert "document." not in panel and "getElementById" not in panel
    app = (REAL_ROOT / "web/app/app.js").read_text(encoding="utf-8")
    for label in ("Model output", "Reference", "Original video", "Demo", "Test model"):
        assert f"'{label}'" in app
    for removed in ("not verified as correct BdSL", "trained on Bangla only", "output is meaningless"):
        assert removed not in app and removed not in (REAL_ROOT / "web/app/index.html").read_text(encoding="utf-8")
