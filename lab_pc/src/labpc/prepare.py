"""Dataset preparation on the Lab PC: spreadsheets -> video inventory -> split -> MediaPipe features
-> QC -> data freeze -> train-only normalization -> preprocessing report.

Every step is safe to re-run: finished work is reused (cached hashes, existing feature files), and
an interrupted run continues where it stopped. Source videos and spreadsheets are only read.
"""
from __future__ import annotations

import time
from pathlib import Path

from bdsl.full.common import digest, read_csv, save_json, write_csv

from .common import context, read_json, say, workspace_lock

STEPS = ("pairs", "manifest", "split", "extract", "qc", "freeze-data", "preprocess", "report")


def make_subset(ws: Path, s: dict, size: int) -> Path:
    """An ENGINEERING subset workspace: a few short videos to test the whole chain quickly.
    Results from it are never research results."""
    ref = read_csv(Path(s["dataset"]["reference_dir"]) / "split.csv")
    canon = [r for r in ref if r["index"] == r["canonical_index"] and float(r["duration_s"] or 99) <= 6.0]
    canon.sort(key=lambda r: digest(["lab-subset", r["index"]]))
    train = [r for r in canon if r["split"] == "train"]
    val = [r for r in canon if r["split"] == "val"]
    n_val = max(2, size // 5)
    chosen = train[:size - n_val] + val[:n_val]
    target = ws / "subsets" / f"subset_{size}"
    target.mkdir(parents=True, exist_ok=True)
    marker = target / "SUBSET.json"
    indexes = sorted((r["index"] for r in chosen), key=int)
    if marker.exists():
        old = read_json(marker)
        if old["indexes"] != indexes:
            raise ValueError(f"{marker} exists with a different selection; delete that subset folder to rebuild it")
    else:
        save_json(marker, {"kind": "ENGINEERING_SUBSET", "size": len(indexes), "indexes": indexes,
                           "rule": "deterministic hash order among canonical clips of at most 6 s; "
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
    actions = {"pairs": data.pairs, "manifest": data.manifest, "split": data.split, "extract": features.extract,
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


def _compare_features(ctx):
    """Frame counts and landmark coverage on this PC versus the frozen research features."""
    ref_dir = Path(ctx.settings["dataset"]["reference_dir"])
    if not (ref_dir / "features.csv").exists() or not ctx.path("data/features.csv").exists():
        return None
    ref = {r["sha256"]: r for r in read_csv(ref_dir / "features.csv")}
    mine = read_csv(ctx.path("data/features.csv"))
    common = [r for r in mine if r["sha256"] in ref]
    same_frames = sum(int(r["frames"]) == int(ref[r["sha256"]]["frames"]) for r in common)
    result = {"videos_compared": len(common), "same_frame_count": same_frames,
              "different_frame_count": len(common) - same_frames}
    if (ref_dir / "coverage.csv").exists() and ctx.path("qc/coverage.csv").exists():
        rc = {r["sha256"]: r for r in read_csv(ref_dir / "coverage.csv")}
        lc = {r["sha256"]: r for r in read_csv(ctx.path("qc/coverage.csv"))}
        both = [k for k in lc if k in rc]
        if both:
            for part in ("body", "lhand", "rhand", "face"):
                key = f"coverage_{part}"
                result[f"mean_{key}_this_pc"] = round(sum(float(lc[k][key]) for k in both) / len(both), 4)
                result[f"mean_{key}_reference"] = round(sum(float(rc[k][key]) for k in both) / len(both), 4)
    return result


def write_report(ctx):
    """PREPROCESSING_REPORT.md + .json: everything a reader needs to trust (or question) the data."""
    g = lambda rel: _maybe(ctx.path(rel))
    report = {"workspace": str(ctx.out), "engineering_subset": ctx.subset is not None,
              "created": time.strftime("%Y-%m-%d %H:%M:%S"),
              "discovery": g("data/DATASET_DISCOVERY.json"), "pairs": g("data/PAIR_PROVENANCE.json"),
              "video_bytes_vs_reference": g("data/REFERENCE_VIDEO_COMPARISON.json"),
              "split": g("data/SPLIT_REPORT.json"), "split_policy": g("data/SPLIT_POLICY_REPORT.json"),
              "extraction": g("state/steps/P04_extract.json"), "qc": g("qc/QC_REPORT.json"),
              "freeze": g("data/DATA_FREEZE.json"), "preprocessing": g("preprocessing/PREPROCESS.json"),
              "length_policy": g("preprocessing/LENGTH_POLICY.json"),
              "features_vs_reference": _compare_features(ctx)}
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
    v = r["video_bytes_vs_reference"]
    if v:
        L += [f"- Same video bytes as the research reference: {v['same_bytes']}; different: {v['different_bytes']}; "
              f"not in the reference list: {v['not_in_reference']} -> **{v['status']}**"]
    p = r["pairs"] or {}
    L += ["", "## 2. Labels and synthetic Bangla input", "",
          f"- Rows: {p.get('rows', '?')}; unique normalized glosses: {p.get('unique_normalized_glosses', '?')}",
          f"- Sentence types: {p.get('type_counts', '?')}",
          "- Bangla inputs are synthetic (generated from the gloss). Human review: NOT PERFORMED."]
    sp, pol = r["split"] or {}, r["split_policy"] or {}
    L += ["", "## 3. Train / validation / test split", "",
          f"- Policy: **{sp.get('policy', '?')}**; counts: {sp.get('counts', '?')}; leakage blocks: {sp.get('blocks', '?')}"]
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
              "- Left/right hand labels follow MediaPipe; mirroring has not been validated (see docs/LIMITATIONS.md)."]
    fw = r["features_vs_reference"]
    if fw:
        L += ["", "## 6. Comparison with the frozen research features", "",
              f"- Videos compared: {fw['videos_compared']}; same frame count: {fw['same_frame_count']}; different: {fw['different_frame_count']}"]
        for part in ("body", "lhand", "rhand", "face"):
            k = f"mean_coverage_{part}"
            if f"{k}_this_pc" in fw:
                L.append(f"- Mean {part} coverage: this PC {fw[k + '_this_pc']}, research reference {fw[k + '_reference']}")
    fr, pp = r["freeze"], r["preprocessing"]
    L += ["", "## 7. Data freeze and normalization", ""]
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
