"""Dataset preparation on the Lab PC, from the raw videos and FinalSheet2.xlsx only:
Model A input sentences -> pairs -> video inventory -> split -> MediaPipe features -> QC -> data
freeze -> train-only normalization -> preprocessing report.

Every step is safe to re-run: finished work is reused (cached hashes, existing feature files), and
an interrupted run continues where it stopped. Source videos and FinalSheet2.xlsx are only read;
everything made from them goes into the workspace.
"""
from __future__ import annotations

import time
from pathlib import Path

from bdsl.full.common import digest, read_csv, save_json

from . import inputs
from .common import context, read_json, say, workspace_lock

STEPS = ("inputs", "pairs", "manifest", "split", "extract", "qc", "freeze-data", "preprocess", "report")
SUBSET_MAX_SECONDS = 6.0


def _duration(path: Path):
    """Seconds of a video from its header (fast, no decoding); None if it cannot be opened."""
    import cv2
    cap = cv2.VideoCapture(str(path))
    try:
        frames, fps = cap.get(cv2.CAP_PROP_FRAME_COUNT), cap.get(cv2.CAP_PROP_FPS)
    finally:
        cap.release()
    return frames / fps if frames > 0 and fps > 0 else None


def make_subset(ws: Path, s: dict, size: int) -> Path:
    """An ENGINEERING subset workspace: a few short videos to test the whole chain quickly.
    One video per meaning, in a fixed hash order, at most 6 s long; 80% train, 20% validation.
    Results from it are never research results."""
    target = ws / "subsets" / f"subset_{size}"
    marker = target / "SUBSET.json"
    if marker.exists():
        indexes = read_json(marker)["indexes"]
    else:
        from .sentences import canonical, read_finalsheet
        first = {}
        for r in read_finalsheet(s["dataset"]["source_workbook"]):
            first.setdefault(canonical(r["gloss"]), r["index"])
        folder = Path(s["dataset"]["video_dir"])
        chosen = []
        for i in sorted(first.values(), key=lambda i: digest(["lab-subset", i])):
            seconds = _duration(folder / f"{i}.mp4")
            if seconds is not None and seconds <= SUBSET_MAX_SECONDS:
                chosen.append(i)
                if len(chosen) == size:
                    break
        if len(chosen) < size:
            raise ValueError(f"Only {len(chosen)} short videos were found in {folder}, {size} are needed. "
                             "Copy the videos first (docs/MANUAL_SETUP_GUIDE.md, step 3).")
        n_val = max(2, size // 5)
        train, val = chosen[:size - n_val], chosen[size - n_val:]
        indexes = sorted(chosen, key=int)
        target.mkdir(parents=True, exist_ok=True)
        save_json(marker, {"kind": "ENGINEERING_SUBSET", "size": len(indexes), "indexes": indexes,
                           "train": sorted(train, key=int), "val": sorted(val, key=int),
                           "rule": f"one video per meaning, fixed hash order, at most {SUBSET_MAX_SECONDS:g} s; "
                                   "80% train, 20% validation; never a research result"})
    save_json(target / "WORKSPACE_KIND.json", {"kind": "engineering_subset", "videos": len(indexes)})
    return target


def run(subset=0, only=None, lab_config=None, work_dir=None, workers=None):
    ctx = context(lab_config=lab_config, work_dir=work_dir)
    ws = ctx.out
    if subset:
        ws = make_subset(ws, ctx.settings, subset)
        ctx = context(lab_config=lab_config, work_dir=ws)
        say(f"ENGINEERING SUBSET of {subset} videos in {ws} (not for results)")
    inputs.use(ctx)
    if workers:
        ctx.settings["hardware"]["extract_workers"] = int(workers)
    with workspace_lock(ws, "prepare"):
        return _run(ctx, only)


def _frozen_ready(ctx) -> bool:
    p = ctx.path("data/DATA_FREEZE.json")
    return p.exists() and read_json(p).get("status") == "READY"


def _run(ctx, only):
    from bdsl.full import data, features
    steps = [only] if only else list(STEPS)
    if not only and _frozen_ready(ctx) and ctx.path("preprocessing/PREPROCESS.json").exists():
        say("The dataset in this workspace is already prepared and frozen. Rewriting the report only.")
        steps = ["report"]
    elif not only and _frozen_ready(ctx):
        steps = ["preprocess", "report"]
    actions = {"inputs": inputs.build, "pairs": data.pairs, "manifest": data.manifest, "split": data.split,
               "extract": features.extract,
               "qc": features.qc, "freeze-data": features.finalize_data, "preprocess": features.preprocess,
               "report": write_report}
    results = {}
    for step in steps:
        started = time.perf_counter()
        say(f"\n=== {step} ===")
        result = actions[step](ctx)
        minutes = (time.perf_counter() - started) / 60
        results[step] = result
        brief = {k: v for k, v in (result or {}).items() if isinstance(v, (str, int, float, bool))} if isinstance(result, dict) else {}
        say(f"--- {step} finished in {minutes:.1f} min {brief if brief else ''}")
        if step == "extract" and result.get("status") not in ("PASS", "BENCHMARK_PASS"):
            say(f"Extraction is INCOMPLETE: {result['failed_this_call']} videos failed (see {ctx.path('qc/extraction_failures.csv')}). "
                "Fix the cause and run prepare_dataset.sh again; finished videos are kept.")
            write_report(ctx)
            return {"status": "INCOMPLETE", "workspace": str(ctx.out), "results": results}
    return {"status": "PASS", "workspace": str(ctx.out),
            "report": str(ctx.path("reports/PREPROCESSING_REPORT.md"))}


def _maybe(path):
    return read_json(path) if Path(path).exists() else None


def _exposure_counts(ctx):
    """Rows in groups that earlier experiments used, per set (the test set must have none)."""
    path = ctx.path("data/split_draft.csv")
    if not path.exists():
        return None
    from bdsl.full.common import yes
    rows = read_csv(path)
    counts = {s: sum(1 for r in rows if r["split"] == s and yes(r.get("prior_exposure"))) for s in ("train", "val", "test")}
    return {"rows": sum(counts.values()), "by_split": counts}


def write_report(ctx):
    """PREPROCESSING_REPORT.md + .json: everything a reader needs to trust (or question) the data."""
    g = lambda rel: _maybe(ctx.path(rel))
    report = {"workspace": str(ctx.out), "engineering_subset": ctx.subset is not None,
              "created": time.strftime("%Y-%m-%d %H:%M:%S"),
              "discovery": g("data/DATASET_DISCOVERY.json"), "inputs": g(inputs.INFO),
              "pairs": g("data/PAIR_PROVENANCE.json"),
              "split": g("data/SPLIT_REPORT.json"), "split_policy": g("data/SPLIT_POLICY_REPORT.json"),
              "exposure": _exposure_counts(ctx),
              "extraction": g("state/steps/P04_extract.json"), "qc": g("qc/QC_REPORT.json"),
              "freeze": g("data/DATA_FREEZE.json"), "preprocessing": g("preprocessing/PREPROCESS.json"),
              "length_policy": g("preprocessing/LENGTH_POLICY.json")}
    failures = read_csv(ctx.path("qc/extraction_failures.csv")) if ctx.path("qc/extraction_failures.csv").exists() else []
    report["extraction_failures"] = len(failures)
    if report["freeze"]:
        report["freeze"] = {k: v for k, v in report["freeze"].items() if k != "qc"}
    save_json(ctx.path("reports/PREPROCESSING_REPORT.json"), report)
    ctx.path("reports/PREPROCESSING_REPORT.md").write_text(_markdown(report, failures), encoding="utf-8", newline="\n")
    return {"status": "WRITTEN", "markdown": str(ctx.path("reports/PREPROCESSING_REPORT.md"))}


def _markdown(r, failures):
    L = ["# Preprocessing report", "", f"Created {r['created']} for workspace `{r['workspace']}`.", ""]
    if r["engineering_subset"]:
        L += ["> **ENGINEERING SUBSET.** A few videos only, to test the chain. Nothing here is a research result.", ""]
    d = r["discovery"] or {}
    L += ["## 1. Raw videos", "",
          f"- Folder: `{d.get('video_dir', 'not checked yet')}`",
          f"- Videos needed: {d.get('expected', '?')}; numbered .mp4 files in the folder: {d.get('found_mp4', '?')}; "
          f"missing: {d.get('missing_count', '?')}; not used (not in the spreadsheet{' or not in this subset' if r['engineering_subset'] else ''}): "
          f"{d.get('extra_count', '?')}"]
    p, inp = r["pairs"] or {}, r["inputs"] or {}
    st = inp.get("stats") or {}
    L += ["", "## 2. Meanings and Model A input sentences", "",
          f"- Rows: {p.get('rows', inp.get('rows', '?'))}; different meanings (glosses): "
          f"{p.get('unique_normalized_glosses', inp.get('meanings', '?'))}",
          f"- FinalSheet2.xlsx: owner-confirmed version: **{inp.get('finalsheet_is_owner_confirmed', '?')}**",
          f"- Input sentences were made on this PC for the whole FinalSheet2 ({st.get('rows', '?')} rows), from each "
          f"meaning by fixed rules that never add words (src/labpc/sentences.py): {st.get('expanded_rows', '?')} rows "
          f"with a grammar fix (`expanded`), {st.get('same_as_gloss_rows', '?')} rows with the meaning's own words (`same_as_gloss`).",
          f"- Every different meaning has a different sentence; {st.get('kept_own_words_to_stay_unique', '?')} meanings "
          f"keep their own words for that reason, and {st.get('near_duplicate_meaning_groups', '?')} groups of "
          "near-duplicate meanings are kept in one set by the split.",
          f"- Meanings flagged for a video check (contradictory or ambiguous words): {st.get('flagged_needs_video_meanings', '?')}",
          f"- Same sentences as tested before delivery: **{inp.get('sentences_as_tested', '?')}**",
          "- The sentences are automatic, not written or reviewed by a person. Human review: NOT PERFORMED."]
    sp, pol, ex = r["split"] or {}, r["split_policy"] or {}, r["exposure"] or {}
    L += ["", "## 3. Train / validation / test split (made on this PC)", "",
          f"- Policy: **{sp.get('policy', '?')}**; counts: {sp.get('counts', '?')}; groups of related videos: {sp.get('blocks', '?')}",
          "- Copies of the same video, the same meaning, near-duplicate meanings and linked recordings always stay "
          "in one set (no leakage between train, validation and test)."]
    if ex:
        L.append(f"- Videos used by earlier experiments (config/prior_exposure.yaml) and their groups: {ex['rows']} rows "
                 f"(train {ex['by_split']['train']}, validation {ex['by_split']['val']}, test **{ex['by_split']['test']}**)")
    if pol.get("policy") == "frozen_reference":
        L += [f"- The frozen research split is kept. Recomputing on this PC would move {pol['recomputed_would_move']} rows "
              "(shown for information; nothing was moved).",
              f"- Leakage warnings: **{pol['leakage_warning_count']}**" +
              (" -> see `data/SPLIT_POLICY_REPORT.json`. They are listed, not fixed, so the research split stays unchanged." if pol["leakage_warning_count"] else " (none)")]
    e = r["extraction"] or {}
    L += ["", "## 4. MediaPipe extraction (Holistic landmarker, VIDEO mode, 15 fps grid)", "",
          f"- Status: **{e.get('status', 'not run')}**; features available: {e.get('available', '?')} of {e.get('expected_unique', '?')} unique videos",
          f"- Failed videos: {r['extraction_failures']}" + (" (see `qc/extraction_failures.csv`)" if r["extraction_failures"] else ""),
          f"- Feature version: `{str(e.get('feature_version', '?'))[:16]}`"]
    for f in failures[:10]:
        L.append(f"  - Index {f['index']}: {f['error'][:160]}")
    q = r["qc"] or {}
    if q:
        L += ["", "## 5. Landmark quality", "",
              "Coverage = share of frames where MediaPipe found the part (p10 / median / p90 over videos):", ""]
        for part, val in (q.get("coverage") or {}).items():
            L.append(f"- {part}: {val}")
        L.append(f"- Any hand: {q.get('any_hand_coverage')}; videos with a hand in under 50% of frames: "
                 f"{q.get('clips_any_hand_below_50pct')}; with no hand at all: {q.get('clips_no_hand_at_all')}")
        tot = q.get("hand_absence_totals") or {}
        for side, stats in tot.items():
            if stats.get("missing"):
                share = stats["out_of_frame_missing"] / max(stats["missing"] - stats.get("missing_no_pose", 0), 1)
                L.append(f"- {side} hand missing in {stats['missing']} frames: {share:.0%} of those (with a body pose) "
                         f"have the wrist outside the picture or not visible, so the hand is probably really absent; "
                         f"{stats['in_frame_missing']} frames are likely detection misses.")
        L += ["- Missing landmarks are never invented: short hand gaps (up to 5 frames) are interpolated and "
              "flagged; longer gaps stay masked and are excluded from losses and metrics.",
              f"- Possible shared-segment links found: {q.get('segment_candidates')}",
              "- Left/right hand labels follow MediaPipe; mirroring has not been validated (see docs/HOW_IT_WORKS.md)."]
    fr, pp = r["freeze"], r["preprocessing"]
    L += ["", "## 6. Data freeze and normalization", ""]
    if fr:
        L += [f"- Data freeze: **{fr.get('status')}** ({fr.get('unique_videos')} unique videos), data hash `{fr.get('data_hash', '')[:16]}`"]
    else:
        L += ["- Data freeze: not done yet"]
    if pp:
        L += [f"- Standardizer and vocabularies fitted on the training split only "
              f"({pp.get('train_canonical_count')} training videos, {pp.get('model_a_train_representatives')} Model A training pairs)"]
        lp = r["length_policy"] or {}
        L += [f"- Longest training clip: {lp.get('train_frame_max')} frames; predicted length guard: {lp.get('predicted_frame_guard')} frames"]
    L += ["", "## What this report cannot tell you", "",
          "- Whether the Bangla sentences mean the same as the signs (no human review).",
          "- Whether MediaPipe's landmarks are accurate for fast finger movements (no ground-truth motion capture).",
          "- Whether two different videos show the same signer (signer identity is unknown).", ""]
    return "\n".join(L)
