"""The Lab PC starts from the raw videos and FinalSheet2.xlsx only: Model A input sentences, the split
inputs and the engineering subset are made on the PC. SYNTHETIC spreadsheets and videos here, plus
the real FinalSheet2.xlsx (shipped with bdsl_avatar_lab) where a test says so. No number here is a result."""
from argparse import Namespace
from collections import defaultdict
from pathlib import Path

import numpy as np
import pytest

from bdsl.full.common import Context, read_csv, read_json, save_json
from conftest import REAL_ROOT


def _ctx(root, work_dir=None):
    return Context(Namespace(project_root=root, work_dir=work_dir, input_dir=None, config=None, lab_config=None,
                             device="cpu", video_root=None, refresh_hashes=False, model_file=None, workers=2,
                             benchmark=False, source=None, paired=None))


def _finalsheet(root, rows):
    import openpyxl
    meta = root / "data/metadata"
    meta.mkdir(parents=True, exist_ok=True)
    book = openpyxl.Workbook()
    book.active.append(["Names", "Index", None])
    for index, meaning in rows:
        book.active.append([meaning, index, None])
    book.save(meta / "FinalSheet2.xlsx")


def _exposure(root, indexes):
    (root / "config/prior_exposure.yaml").write_text("indexes:\n  - [" + ", ".join(map(str, indexes)) + "]\n",
                                                     encoding="utf-8")


# ------------------------------------------------------------------ sentence rules
@pytest.mark.parametrize("meaning, sentence, kind", [
    ("আমি ভারত যাব", "আমি ভারতে যাব।", "expanded"),                  # destination case
    ("আমি স্কুল এ যাই", "আমি স্কুলে যাই।", "expanded"),               # separated case particle joined
    ("মা এর বাড়ি", "মায়ের বাড়ি।", "expanded"),                     # genitive joined
    ("সে কোথায় যাবে", "সে কোথায় যাবে?", "same_as_gloss"),           # question mark, own words
    ("আমি ভাল আছি", "আমি ভালো আছি।", "same_as_gloss"),              # spelling fix only
])
def test_sentence_rules_only_use_words_already_in_the_meaning(meaning, sentence, kind):
    from labpc import sentences
    out = sentences.sentence_for(meaning, rewrites={})
    assert out["sentence"] == sentences.nfc(sentence) and out["type"] == kind, out


def test_ambiguous_meanings_keep_their_words_and_are_flagged():
    from labpc import sentences
    out = sentences.sentence_for("আমার জর", rewrites={})
    assert out["sentence"] == sentences.nfc("আমার জর।") and out["flags"] == [sentences.NEEDS_VIDEO]


def test_every_meaning_gets_a_different_sentence_and_near_duplicates_are_linked():
    from labpc import sentences
    rows = [{"index": "1", "gloss": "আমি স্কুল এ যাই"}, {"index": "2", "gloss": "আমি স্কুলে যাই"},
            {"index": "3", "gloss": "আমি স্কুলে যাই।"}, {"index": "4", "gloss": "আমি ভারত যাব"}]
    out = sentences.generate(rows, rewrites={})
    by_index = {t["index"]: t["sentence"] for t in out["rows"]}
    assert by_index["2"] == by_index["3"] == sentences.nfc("আমি স্কুলে যাই।")       # same meaning, same sentence
    assert by_index["1"] == sentences.nfc("আমি স্কুল এ যাই।")                       # near-duplicate keeps its words
    assert len({sentences.canonical(m["sentence"]) for m in out["meanings"]}) == len(out["meanings"]) == 3
    assert out["related_groups"] == [[sentences.canonical("আমি স্কুল এ যাই"), sentences.canonical("আমি স্কুলে যাই")]]
    assert out["stats"]["kept_own_words_to_stay_unique"] == 1
    assert sentences.generate(rows, rewrites={})["fingerprint"] == out["fingerprint"]   # deterministic


def test_real_finalsheet_gives_exactly_the_tested_sentences():
    from labpc import sentences
    path = REAL_ROOT / "data/metadata/FinalSheet2.xlsx"
    if not path.is_file():
        pytest.skip("FinalSheet2.xlsx not present in this copy")
    rows = sentences.read_finalsheet(path)
    out = sentences.generate(rows)
    assert out["fingerprint"] == sentences.EXPECTED_FINGERPRINT
    st = out["stats"]
    assert (st["rows"], st["meanings"], st["hand_written_fixes_used"]) == (5010, 3378, 348)
    assert st["expanded_rows"] + st["same_as_gloss_rows"] == 5010
    assert len({sentences.canonical(m["sentence"]) for m in out["meanings"]}) == 3378     # all different
    keys = {m["key"] for m in out["meanings"]}
    assert set(sentences.load_rewrites()) <= keys                                       # every fix is used
    assert all(t["sentence"].strip() for t in out["rows"])                               # never blank


# ------------------------------------------------------------------ inputs -> research pipeline
def test_inputs_are_built_in_the_workspace_and_accepted_by_the_pipeline(lab_root):
    from bdsl.full import data
    from labpc import inputs
    _finalsheet(lab_root, [(0, "আমি স্কুল এ যাই"), (1, "আমি স্কুলে যাই"), (2, "আমি স্কুলে যাই"),
                           (3, "আমি ভারত যাব"), (784, "সে কোথায় যাবে")])
    _exposure(lab_root, [3])
    ctx = inputs.use(_ctx(lab_root))
    result = inputs.build(ctx)
    assert result["status"] == "PASS" and result["rows"] == 5 and result["meanings"] == 4
    draft = {r["Index"]: r for r in read_csv(ctx.path(inputs.DRAFT))}
    assert draft["3"]["Prior_Exposure"] == "true" and draft["0"]["Prior_Exposure"] == "false"
    assert draft["0"]["Block_ID"] == draft["1"]["Block_ID"] == draft["2"]["Block_ID"] != ""
    assert all(r["Split"] == "" for r in draft.values())                                # no fixed split
    meta = data.pairs(ctx)                                                               # the research step accepts them
    assert meta["rows"] == 5 and meta["unique_normalized_glosses"] == 4
    rows = read_csv(ctx.path("data/paired_manifest.csv"))
    for r in rows:
        r["sha256"] = f"video{r['index']}"
    out = data.make_split(rows)
    split = {r["index"]: r["split"] for r in out}
    assert split["0"] == split["1"] == split["2"]                                         # near-duplicates together
    assert split["3"] != "test"                                                          # used before: never test
    # Same inputs again: nothing rewritten. Changed exposure after the data freeze: refused.
    assert inputs.build(ctx)["identity"] == result["identity"]
    save_json(ctx.path("data/DATA_FREEZE.json"), {"status": "READY"})
    _exposure(lab_root, [3, 784])
    with pytest.raises(ValueError, match="changed after this workspace was prepared"):
        inputs.build(ctx)


def test_exposure_list_must_name_rows_of_finalsheet(lab_root):
    from labpc import inputs
    _finalsheet(lab_root, [(0, "আমি যাই")])
    _exposure(lab_root, [99])
    with pytest.raises(ValueError, match="not in FinalSheet2"):
        inputs.build(inputs.use(_ctx(lab_root)))
    (lab_root / "config/prior_exposure.yaml").unlink()
    with pytest.raises(ValueError, match="missing"):
        inputs.build(inputs.use(_ctx(lab_root)))


def test_fresh_split_of_the_real_finalsheet_keeps_groups_together_and_used_videos_out_of_test(tmp_path, monkeypatch):
    """REAL FinalSheet2 and the shipped exposure list; video fingerprints from the real manifest when
    the earlier project files are present here, otherwise one fingerprint per row."""
    import shutil
    from bdsl.full import data
    from conftest import make_root
    from labpc import inputs
    source = REAL_ROOT / "data/metadata/FinalSheet2.xlsx"
    if not source.is_file():
        pytest.skip("FinalSheet2.xlsx not present in this copy")
    root = make_root(tmp_path)
    (root / "data/metadata").mkdir(parents=True)
    shutil.copy(source, root / "data/metadata/FinalSheet2.xlsx")
    shutil.copy(REAL_ROOT / "config/prior_exposure.yaml", root / "config/prior_exposure.yaml")
    monkeypatch.setenv("BDSL_LAB_ROOT", str(root))
    for name in ("BDSL_VIDEO_DIR", "BDSL_WORKSPACE", "BDSL_LAB_CONFIG"):
        monkeypatch.delenv(name, raising=False)
    ctx = inputs.use(_ctx(root))
    inputs.build(ctx)
    data.pairs(ctx)
    rows = read_csv(ctx.path("data/paired_manifest.csv"))
    for r in rows:
        r["sha256"] = f"video{r['index']}"
    out = data.make_split(rows, [(3456, 3457), (3457, 3458)])        # raises on any cross-split leakage
    counts = {s: sum(r["split"] == s for r in out) for s in ("train", "val", "test")}
    assert sum(counts.values()) == 5010 and all(counts.values())
    assert 0.05 < counts["test"] / 5010 < 0.15 and 0.05 < counts["val"] / 5010 < 0.15
    exposed = set(inputs.prior_exposure(REAL_ROOT))
    assert not [r for r in out if r["index"] in exposed and r["split"] == "test"]
    by_block = defaultdict(set)
    for r in out:
        by_block[r["block_id"]].add(r["split"])
    assert all(len(v) == 1 for v in by_block.values())


# ------------------------------------------------------------------ engineering subset without reference files
def _clip(path, frames):
    import cv2
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 30, (64, 48))
    for t in range(frames):
        writer.write(np.full((48, 64, 3), (t * 3) % 255, np.uint8))
    writer.release()


def test_engineering_subset_picks_short_videos_one_per_meaning(lab_root, tmp_path):
    from labpc.prepare import make_subset
    from bdsl.settings import load_settings
    meanings = [(i, f"আমি যাই {i}") for i in range(8)] + [(8, "আমি যাই 0")]   # 8 repeats meaning 0
    _finalsheet(lab_root, meanings)
    videos = tmp_path / "videos"
    videos.mkdir()
    for i, _ in meanings:
        _clip(videos / f"{i}.mp4", 300 if i == 5 else 20)                  # video 5 lasts 10 s
    s = load_settings(lab_root)
    target = make_subset(Path(s["workspace_dir"]), s, 5)
    info = read_json(target / "SUBSET.json")
    assert len(info["indexes"]) == 5 and "5" not in info["indexes"] and "8" not in info["indexes"]
    assert len(info["train"]) == 3 and len(info["val"]) == 2
    assert make_subset(Path(s["workspace_dir"]), s, 5) == target                  # reused, not chosen again
    with pytest.raises(ValueError, match="short videos"):
        make_subset(Path(s["workspace_dir"]), s, 9)
