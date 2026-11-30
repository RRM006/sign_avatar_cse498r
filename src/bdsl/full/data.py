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

def pairs(ctx):
    source = Path(ctx.args.source or ctx.root / "dataset/initial_dataset/FinalSheet2.xlsx")
    paired = Path(ctx.args.paired or ctx.root / "work/paired_dataset/FinalSheet2_paired.xlsx")
    before = {str(source): sha256_file(source), str(paired): sha256_file(paired)}
    draft_path = ctx.root / "work/paired_dataset/paired_split.csv"
    rows = validate_pairs(source, paired, read_csv(draft_path) if draft_path.exists() else [])
    target = ctx.path("data/paired_manifest.csv")
    write_csv(target, rows)
    representatives = [r for r in rows if r["model_a_rep"]]
    review = [{"index": r["index"], "gloss": r["gloss"], "bangla": r["bangla"],
               "sentence_type": r["sentence_type"], "reviewer_code": "", "review_date": "",
               "meaning_preserved": "", "grammar_ok": "", "video_checked": "", "notes": "",
               "status": "NOT_PERFORMED"} for r in rows]
    rep_ids = {r["index"] for r in representatives}
    write_csv(ctx.path("review/pair_review.csv"), [r for r in review if r["index"] in rep_ids])
    write_csv(ctx.path("review/same_as_gloss.csv"), [r for r in rows if r["sentence_type"] == "same_as_gloss"])
    sample = ctx.root / "work/paired_dataset/manual_review_sample.csv"
    if sample.exists():
        wanted = {index(r["Index"]) for r in read_csv(sample)}
        write_csv(ctx.path("review/pair_review_sample.csv"), [r for r in review if r["index"] in wanted])
    meta = {"source": LABEL_SOURCE, "normalizer": NORMALIZER, "synthetic_input": True,
            "human_review": "NOT_PERFORMED", "rows": len(rows), "unique_normalized_glosses": len(representatives),
            "type_counts": {k: sum(r["sentence_type"] == k for r in rows) for k in ("expanded", "same_as_gloss")},
            "reclassified": sum(r["type_reclassified"] for r in rows),
            "inputs": {"source_sha256": before[str(source)], "paired_sha256": before[str(paired)]},
            "paired_manifest_hash": sha256_text_canonical(target), "at": utc()}
    for name, h in before.items():
        if sha256_file(name) != h:
            raise RuntimeError("Read-only workbook changed during pairing")
    save_json(ctx.path("data/PAIR_PROVENANCE.json"), meta)
    ctx.record("P02", "PASS", **meta)
    return meta

def manifest(ctx):
    from ..data.video import probe_video
    source = Path(ctx.args.video_root or ctx.root / "dataset/initial_dataset/SIGN_LANGUAGE_DATA")
    paired = read_csv(ctx.source("data/paired_manifest.csv"))
    cache_path = ctx.path("data/manifest_cache.json")
    cache = read_json(cache_path) if cache_path.exists() else {}
    rows = []
    pending_cache = 0
    actual = {index(p.stem) for p in source.glob("*.mp4")}
    if actual != {r["index"] for r in paired}:
        raise ValueError("Source video filenames differ from paired Index coverage")
    for r in sorted(paired, key=lambda x: int(x["index"])):
        p = source / f"{r['index']}.mp4"
        stat = p.stat()
        cached = cache.get(r["index"])
        if (not getattr(ctx.args, "refresh_hashes", False) and cached
                and cached.get("bytes") == stat.st_size and cached.get("mtime_ns") == stat.st_mtime_ns):
            info = cached
        else:
            info = probe_video(p)
            cache[r["index"]] = info
            pending_cache += 1
            # Bound checkpoint traffic while retaining all earlier verified cache entries.
            if pending_cache >= 25:
                save_json(cache_path, cache)
                pending_cache = 0
        if not info.get("opened") or not info.get("decode_ok"):
            if pending_cache:
                save_json(cache_path, cache)
            raise ValueError(f"Unreadable source video Index {r['index']}; no source file modified")
        rows.append({**r, **info, "video_relpath": p.name})
    if pending_cache:
        save_json(cache_path, cache)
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
            "manifest_hash": sha256_text_canonical(ctx.path("data/manifest.csv")), "source_read_only": True}
    ctx.record("P03_manifest", "PASS", **info)
    return info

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

def split(ctx, finalize=False):
    if finalize:
        from .features import finalize_data
        return finalize_data(ctx)
    rows = read_csv(ctx.source("data/manifest.csv"))
    # Owner-confirmed known edited segment links; candidates add conservative links after QC.
    links = [(3456, 3457), (3457, 3458)]
    candidates = ctx.path("qc/segment_candidates.csv")
    if candidates.exists():
        links += [(r["index_a"], r["index_b"]) for r in read_csv(candidates) if yes(r["join_conservatively"])]
    rows = make_split(rows, links)
    write_csv(ctx.path("data/split_draft.csv"), rows)
    write_csv(ctx.path("data/groups.csv"), [{"index": r["index"], "block_id": r["block_id"]} for r in rows])
    write_csv(ctx.path("data/exposure.csv"), [{"index": r["index"], "sha256": r["sha256"],
                                           "prior_exposure": r["prior_exposure"]} for r in rows])
    summary = {"rows": len(rows), "blocks": len({r["block_id"] for r in rows}),
               "counts": {s: sum(r["split"] == s for r in rows) for s in ("train", "val", "test")},
               "known_checks": "PASS", "signer_disjoint": "UNKNOWN", "unknown_segment_overlap": "not ruled out"}
    save_json(ctx.path("data/SPLIT_REPORT.json"), summary)
    ctx.record("P03_split", "PASS", **summary)
    return summary
