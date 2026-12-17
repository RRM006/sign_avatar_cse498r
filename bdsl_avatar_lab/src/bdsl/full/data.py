"""P02/P03: original Names pairing, exact aliases and connected-component splits."""
from __future__ import annotations
import json
from pathlib import Path
from collections import defaultdict
from ..io import sha256_file, sha256_text_canonical
from .common import LABEL_SOURCE, NORMALIZER, digest, index, norm, read_csv, read_json, save_json, write_csv, yes, utc

def workbook_rows(path, required, sheet=None):
    import openpyxl
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        page = book[sheet] if sheet else book.worksheets[0]
        values = page.iter_rows(values_only=True)
        header = next(values)
        cols = {str(k).strip(): i for i, k in enumerate(header) if k is not None}
        if not set(required) <= set(cols):
            raise ValueError(f"Workbook lacks columns {required}")
        out = []
        for row in values:
            if not any(v is not None for v in row):
                continue
            out.append({k: row[cols[k]] for k in required})
        return out
    finally:
        book.close()

def validate_pairs(source, paired, draft=None):
    original = workbook_rows(source, ("Index", "Names"))
    generated = workbook_rows(paired, ("Index", "Gloss (Names)", "Bangla_Sentence", "Sentence_Type"))
    orig = {}
    for r in original:
        key = index(r["Index"])
        if key in orig or not isinstance(r["Names"], str) or not norm(r["Names"]):
            raise ValueError(f"Duplicate/empty original gloss Index {key}")
        orig[key] = r["Names"]
    rows, seen = [], set()
    for r in generated:
        key = index(r["Index"])
        if key in seen or key not in orig or r["Gloss (Names)"] != orig[key]:
            raise ValueError(f"Pair/source mismatch Index {key}")
        seen.add(key)
        text, kind = r["Bangla_Sentence"], r["Sentence_Type"]
        if not isinstance(text, str) or not norm(text) or kind not in ("expanded", "same_as_gloss"):
            raise ValueError(f"Empty input/invalid Sentence_Type Index {key}")
        effective = "same_as_gloss" if norm(text) == norm(orig[key]) else kind
        rows.append({"index": key, "gloss": orig[key], "bangla": text, "sentence_type": effective,
                     "sentence_type_original": kind, "type_reclassified": effective != kind,
                     "gloss_norm": norm(orig[key]), "bangla_norm": norm(text),
                     "synthetic_input": True, "label_source": LABEL_SOURCE, "human_review": "NOT_PERFORMED"})
    if seen != set(orig):
        raise ValueError("Paired workbook does not cover every original Index")
    drafts = {index(r["Index"]): r for r in (draft or [])}
    first = {}
    for r in sorted(rows, key=lambda x: int(x["index"])):
        first.setdefault(r["gloss_norm"], r["index"])
        d = drafts.get(r["index"], {})
        r.update(model_a_rep=r["index"] == first[r["gloss_norm"]],
                 draft_split=d.get("Split", ""), draft_block=d.get("Block_ID", ""),
                 prior_exposure=yes(d.get("Prior_Exposure", "false")),
                 review_flags=d.get("Review_Flags", ""))
    return rows

def _setting(ctx, key):
    return Path(ctx.settings["dataset"][key])

def pairs(ctx):
    """P02: validate the paired workbook against the original Names workbook (both read-only)."""
    source = Path(getattr(ctx.args, "source", None) or _setting(ctx, "source_workbook"))
    paired = Path(getattr(ctx.args, "paired", None) or _setting(ctx, "paired_workbook"))
    for p in (source, paired):
        if not p.is_file():
            raise ValueError(f"Missing dataset spreadsheet: {p}")
    before = {str(source): sha256_file(source), str(paired): sha256_file(paired)}
    draft_path = _setting(ctx, "draft_split")
    rows = validate_pairs(source, paired, read_csv(draft_path) if draft_path.exists() else [])
    if ctx.subset is not None:
        # Engineering subset: the full workbook is still validated; only the chosen rows go on.
        rows = [r for r in rows if r["index"] in ctx.subset]
    target = ctx.path("data/paired_manifest.csv")
    write_csv(target, rows)
    representatives = [r for r in rows if r["model_a_rep"]]
    review = [{"index": r["index"], "gloss": r["gloss"], "bangla": r["bangla"],
               "sentence_type": r["sentence_type"], "reviewer_code": "", "review_date": "",
               "meaning_preserved": "", "grammar_ok": "", "video_checked": "", "notes": "",
               "status": "NOT_PERFORMED"} for r in rows]
    rep_ids = {r["index"] for r in representatives}
    review_fields = list(review[0]) if review else ["index"]
    row_fields = list(rows[0]) if rows else ["index"]
    write_csv(ctx.path("review/OPTIONAL_pair_review.csv"), [r for r in review if r["index"] in rep_ids], review_fields)
    write_csv(ctx.path("review/same_as_gloss.csv"), [r for r in rows if r["sentence_type"] == "same_as_gloss"], row_fields)
    sample = _setting(ctx, "review_sample")
    if sample.exists():
        wanted = {index(r["Index"]) for r in read_csv(sample)}
        write_csv(ctx.path("review/OPTIONAL_pair_review_sample.csv"), [r for r in review if r["index"] in wanted], review_fields)
    meta = {"source": LABEL_SOURCE, "normalizer": NORMALIZER, "synthetic_input": True,
            "human_review": "NOT_PERFORMED", "rows": len(rows), "unique_normalized_glosses": len(representatives),
            "type_counts": {k: sum(r["sentence_type"] == k for r in rows) for k in ("expanded", "same_as_gloss")},
            "reclassified": sum(r["type_reclassified"] for r in rows),
            "engineering_subset": ctx.subset is not None,
            "inputs": {"source_sha256": before[str(source)], "paired_sha256": before[str(paired)]},
            "paired_manifest_hash": sha256_text_canonical(target), "at": utc()}
    for name, h in before.items():
        if sha256_file(name) != h:
            raise RuntimeError("Read-only workbook changed during pairing")
    save_json(ctx.path("data/PAIR_PROVENANCE.json"), meta)
    ctx.record("P02", "PASS", **meta)
    return meta

def discover_videos(video_root, expected):
    """Inventory of the raw video folder against the expected Index set. Never modifies files."""
    video_root = Path(video_root)
    report = {"video_dir": str(video_root), "exists": video_root.is_dir(), "expected": len(expected)}
    if not video_root.is_dir():
        report.update(status="FAIL", problem="The configured video folder does not exist")
        return report, {}
    found, unexpected, nested = {}, [], 0
    for p in sorted(video_root.iterdir()):
        if p.is_dir():
            nested += sum(1 for q in p.rglob("*") if q.suffix.lower() == ".mp4")
            continue
        if p.suffix.lower() != ".mp4":
            if not p.name.startswith("."):
                unexpected.append(p.name)
            continue
        try:
            key = index(p.stem)
        except ValueError:
            unexpected.append(p.name)
            continue
        if key in found:
            unexpected.append(p.name)
            continue
        found[key] = p
    missing = sorted(set(expected) - set(found), key=int)
    extra = sorted(set(found) - set(expected), key=int)
    report.update(found_mp4=len(found), missing=missing[:200], missing_count=len(missing),
                  extra_not_in_spreadsheet=extra[:200], extra_count=len(extra),
                  unexpected_files=unexpected[:200], unexpected_count=len(unexpected),
                  mp4_in_subfolders=nested,
                  status="PASS" if not missing else "FAIL",
                  problem=None if not missing else (
                      "Some expected videos are missing. Check dataset.video_dir in config/lab_pc.yaml"
                      + (" (videos were found in subfolders; all videos must be directly inside video_dir)" if nested else "")))
    return report, {k: v for k, v in found.items() if k in set(expected)}

def manifest(ctx):
    """P03a: SHA-256 + OpenCV probe of every needed video (parallel, cached, read-only)."""
    from concurrent.futures import ThreadPoolExecutor
    from ..data.video import probe_video
    source = Path(getattr(ctx.args, "video_root", None) or _setting(ctx, "video_dir"))
    paired = read_csv(ctx.source("data/paired_manifest.csv"))
    expected = [r["index"] for r in paired]
    discovery, paths = discover_videos(source, expected)
    save_json(ctx.path("data/DATASET_DISCOVERY.json"), discovery)
    if discovery["status"] != "PASS":
        ctx.record("P03_manifest", "FAIL", **{k: discovery[k] for k in ("video_dir", "missing_count", "problem")})
        raise ValueError(f"{discovery['problem']}: {discovery['missing_count']} missing "
                         f"(first: {discovery['missing'][:10]}). Report: data/DATASET_DISCOVERY.json")
    if ctx.subset is None and discovery["extra_count"]:
        # Extra numbered videos are reported, never used: the spreadsheet defines the dataset.
        pass
    cache_path = ctx.path("data/manifest_cache.json")
    cache = read_json(cache_path) if cache_path.exists() else {}
    todo = []
    for r in paired:
        stat = paths[r["index"]].stat()
        cached = cache.get(r["index"])
        if not (not getattr(ctx.args, "refresh_hashes", False) and cached
                and cached.get("bytes") == stat.st_size and cached.get("mtime_ns") == stat.st_mtime_ns):
            todo.append(r["index"])
    workers = int(ctx.settings["hardware"]["manifest_workers"])
    print(f"[manifest] {len(paired) - len(todo)} cached, {len(todo)} to hash and probe with {workers} threads", flush=True)
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for key, info in zip(todo, pool.map(lambda k: probe_video(paths[k]), todo)):
            cache[key] = info
            done += 1
            if done % 100 == 0 or done == len(todo):
                save_json(cache_path, cache)
                print(f"[manifest] {done}/{len(todo)} videos probed", flush=True)
    rows = []
    bad = []
    for r in sorted(paired, key=lambda x: int(x["index"])):
        info = cache[r["index"]]
        if not info.get("opened") or not info.get("decode_ok"):
            bad.append(r["index"])
        rows.append({**r, **{k: info[k] for k in sorted(info)}, "video_relpath": paths[r["index"]].name})
    if bad:
        save_json(ctx.path("data/UNREADABLE_VIDEOS.json"), {"indexes": bad})
        raise ValueError(f"{len(bad)} unreadable source videos (first: {bad[:10]}); no source file modified")
    canon = {}
    labels = defaultdict(set)
    for r in rows:
        labels[r["sha256"]].add(r["gloss_norm"])
    for r in rows:
        canon.setdefault(r["sha256"], r["index"])
        r["canonical_index"] = canon[r["sha256"]]
        r["sha_distinct_gloss_count"] = len(labels[r["sha256"]])
    write_csv(ctx.path("data/manifest.csv"), rows)
    write_csv(ctx.path("data/aliases.csv"), [{"index": r["index"], "sha256": r["sha256"],
                                           "canonical_index": r["canonical_index"]} for r in rows])
    info = {"rows": len(rows), "unique_video_hashes": len(canon),
            "hashes_with_multiple_glosses": sum(len(v) > 1 for v in labels.values()),
            "canonical_policy": "Lowest original Index per byte-identical recording; retain every original label/Index alias and flag differing normalized labels",
            "manifest_hash": sha256_text_canonical(ctx.path("data/manifest.csv")), "source_read_only": True,
            "reference_comparison": compare_with_reference(ctx, rows)}
    ctx.record("P03_manifest", "PASS", **info)
    return info

def compare_with_reference(ctx, rows):
    """Are these the same video bytes that produced the frozen research split? (by Index + SHA-256)"""
    ref_path = _setting(ctx, "reference_dir") / "manifest.csv"
    if not ref_path.exists():
        return {"status": "NO_REFERENCE"}
    ref = {r["index"]: r for r in read_csv(ref_path)}
    same = [r["index"] for r in rows if r["index"] in ref and ref[r["index"]]["sha256"] == r["sha256"]]
    differ = [r["index"] for r in rows if r["index"] in ref and ref[r["index"]]["sha256"] != r["sha256"]]
    absent = [r["index"] for r in rows if r["index"] not in ref]
    result = {"status": "IDENTICAL" if not differ and not absent else "DIFFERENT",
              "same_bytes": len(same), "different_bytes": len(differ), "not_in_reference": len(absent),
              "different_examples": differ[:20]}
    save_json(ctx.path("data/REFERENCE_VIDEO_COMPARISON.json"), result)
    return result

class Union:
    def __init__(self, keys):
        self.parent = {k: k for k in keys}
    def root(self, k):
        while self.parent[k] != k:
            self.parent[k] = self.parent[self.parent[k]]
            k = self.parent[k]
        return k
    def join(self, a, b):
        a, b = self.root(a), self.root(b)
        if a != b:
            self.parent[max(a, b, key=int)] = min(a, b, key=int)

def make_split(rows, known_links=()):
    uf = Union([r["index"] for r in rows])
    for field in ("sha256", "gloss_norm", "bangla_norm", "draft_block"):
        first = {}
        for r in rows:
            value = r.get(field, "")
            if value:
                if value in first:
                    uf.join(r["index"], first[value])
                first.setdefault(value, r["index"])
    for a, b in known_links:
        if str(a) in uf.parent and str(b) in uf.parent:
            uf.join(str(a), str(b))
    groups = defaultdict(list)
    for r in rows:
        groups[uf.root(r["index"])].append(r)
    out = []
    for key, members in groups.items():
        prior = {r.get("draft_split") for r in members}
        exposed = any(yes(r.get("prior_exposure")) for r in members)
        sp = next((s for s in ("train", "val", "test") if s in prior), None)
        if sp is None:
            bucket = int(digest(["full-v1", key])[:8], 16) % 100
            sp = "train" if bucket < 80 else "val" if bucket < 90 else "test"
        if sp == "test" and exposed:
            sp = "val"
        for r in members:
            out.append({**r, "block_id": f"block_{key}", "split": sp, "prior_exposure": exposed})
    for field in ("block_id", "sha256", "gloss_norm", "bangla_norm"):
        memberships = defaultdict(set)
        for r in out:
            memberships[r[field]].add(r["split"])
        if any(len(v) != 1 for v in memberships.values()):
            raise AssertionError(f"Cross-split leakage: {field}")
    return sorted(out, key=lambda r: int(r["index"]))

def _segment_links(ctx):
    links = [(3456, 3457), (3457, 3458)]  # owner-confirmed known edited segment links
    candidates = ctx.path("qc/segment_candidates.csv")
    if candidates.exists():
        links += [(r["index_a"], r["index_b"]) for r in read_csv(candidates) if yes(r["join_conservatively"])]
    return links

def apply_reference_split(ctx, rows, links):
    """frozen_reference policy: keep the frozen research split; report (never hide) new leakage evidence."""
    ref_path = _setting(ctx, "reference_dir") / "split.csv"
    if not ref_path.exists():
        raise ValueError(f"split_policy is frozen_reference but {ref_path} is missing")
    ref = {r["index"]: r for r in read_csv(ref_path)}
    missing = [r["index"] for r in rows if r["index"] not in ref]
    if missing:
        raise ValueError(f"{len(missing)} rows are absent from the frozen reference split (first {missing[:10]})")
    recomputed = {r["index"]: r["split"] for r in rows}
    out = []
    for r in rows:
        f = ref[r["index"]]
        out.append({**r, "split": f["split"], "block_id": f["block_id"], "prior_exposure": yes(f["prior_exposure"]),
                    "recomputed_split": recomputed[r["index"]]})
    by_index = {r["index"]: r for r in out}
    problems = []
    for field in ("sha256", "gloss_norm", "bangla_norm", "block_id"):
        memberships = defaultdict(set)
        for r in out:
            memberships[r[field]].add(r["split"])
        problems += [{"type": f"shared_{field}", "value": k[:80], "splits": sorted(v)} for k, v in memberships.items() if len(v) > 1]
    for a, b in links:
        a, b = str(a), str(b)
        if a in by_index and b in by_index and by_index[a]["split"] != by_index[b]["split"]:
            problems.append({"type": "segment_link_crosses_split", "index_a": a, "index_b": b,
                             "split_a": by_index[a]["split"], "split_b": by_index[b]["split"]})
    moved = [r["index"] for r in out if r["split"] != r["recomputed_split"]]
    report = {"policy": "frozen_reference", "reference": str(ref_path),
              "rows": len(out), "recomputed_would_move": len(moved), "moved_examples": moved[:30],
              "leakage_warnings": problems, "leakage_warning_count": len(problems),
              "status": "PASS" if not problems else "PASS_WITH_LEAKAGE_WARNINGS",
              "meaning": ("The frozen research split (data/research_reference) is kept unchanged. "
                          "Any leakage evidence found on this machine is listed here and in the "
                          "preprocessing report; it is never silently fixed by moving videos.")}
    save_json(ctx.path("data/SPLIT_POLICY_REPORT.json"), report)
    return out, report

def split(ctx, finalize=False):
    if finalize:
        from .features import finalize_data
        return finalize_data(ctx)
    rows = read_csv(ctx.source("data/manifest.csv"))
    links = _segment_links(ctx)
    rows = make_split(rows, links)
    policy = ctx.settings["dataset"]["split_policy"]
    policy_report = {"policy": "recompute", "status": "PASS"}
    if policy == "frozen_reference":
        rows, policy_report = apply_reference_split(ctx, rows, links)
    write_csv(ctx.path("data/split_draft.csv"), rows)
    write_csv(ctx.path("data/groups.csv"), [{"index": r["index"], "block_id": r["block_id"]} for r in rows])
    write_csv(ctx.path("data/exposure.csv"), [{"index": r["index"], "sha256": r["sha256"],
                                           "prior_exposure": r["prior_exposure"]} for r in rows])
    summary = {"rows": len(rows), "blocks": len({r["block_id"] for r in rows}),
               "counts": {s: sum(r["split"] == s for r in rows) for s in ("train", "val", "test")},
               "policy": policy, "policy_status": policy_report["status"],
               "leakage_warning_count": policy_report.get("leakage_warning_count", 0),
               "signer_disjoint": "UNKNOWN", "unknown_segment_overlap": "not ruled out"}
    save_json(ctx.path("data/SPLIT_REPORT.json"), summary)
    ctx.record("P03_split", "PASS", **summary)
    return summary
