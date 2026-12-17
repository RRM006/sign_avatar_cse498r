"""Exact dataset-reference lookup (normalized Bangla text equality). No semantic search, no download.

Before the final evaluation is complete, only train and validation rows can be shown, so the
held-out test set stays unseen. After it is complete, every split can be shown.
"""
from __future__ import annotations
from .common import norm, read_json

def final_complete(ctx):
    p = ctx.source("state/FINAL_TEST_STATE.json")
    return p.exists() and read_json(p).get("state") == "COMPLETE"

def candidates(ctx, pool="train"):
    if pool == "all":
        if not final_complete(ctx):
            raise ValueError("The full reference pool is allowed only after the final evaluation")
        prior_access = getattr(ctx, "_final_access", False)
        ctx._final_access = True
        try:
            return [r for sp in ("train", "val", "test") for r in ctx.rows(sp, final=True)]
        finally:
            ctx._final_access = prior_access
    if pool not in ("train", "val", "train+val"):
        raise ValueError("Invalid reference pool")
    return [r for sp in (("train", "val") if pool == "train+val" else (pool,)) for r in ctx.rows(sp)]

def exact_matches(ctx, query, pool=None):
    """All rows whose normalized Bangla sentence equals the normalized query, lowest Index first."""
    pool = pool or ("all" if final_complete(ctx) else "train+val")
    q = norm(query)
    rows = [r for r in candidates(ctx, pool) if r["bangla_norm"] == q]
    return sorted(rows, key=lambda r: int(r["index"])), pool

def retrieve(ctx, query=None):
    query = query if query is not None else ctx.args.query
    matches, pool = exact_matches(ctx, query, getattr(ctx.args, "pool", None))
    if not matches:
        return {"status": "no_exact_match", "index": None, "query": query, "pool": pool}
    r = matches[0]
    return {"status": "exact_paired_sentence", "index": r["index"], "gloss": r["gloss"], "paired_bangla": r["bangla"],
            "split": r["split"], "aliases": [m["index"] for m in matches], "query": query, "pool": pool,
            "synthetic_pairing": True, "meaning_validation": "NOT_PERFORMED"}
