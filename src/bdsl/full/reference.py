"""P12 exact/local pinned-LaBSE reference search. No dependency/model download."""
from __future__ import annotations
from pathlib import Path
import numpy as np
from ..io import sha256_file
from .common import digest, norm, read_csv, read_json, save_json, utc

def candidates(ctx, pool="train"):
    if pool == "all":
        state = read_json(ctx.source("state/FINAL_TEST_STATE.json"))
        if state["state"] != "COMPLETE":
            raise ValueError("Full reference pool is allowed only after final evaluation")
        prior_access = getattr(ctx, "_final_access", False)
        ctx._final_access = True
        try:
            return [r for sp in ("train", "val", "test") for r in ctx.rows(sp, final=True)]
        finally:
            ctx._final_access = prior_access
    if pool not in ("train", "val"):
        raise ValueError("Invalid reference pool")
    return ctx.rows(pool)

def local_encoder(directory):
    directory = Path(directory)
    if not directory.is_dir():
        raise ValueError("Pinned local LaBSE directory unavailable; no model downloaded")
    identity = read_json(directory / "MODEL_IDENTITY.json")
    if identity.get("repo_id") != "sentence-transformers/LaBSE" or not identity.get("revision"):
        raise ValueError("Local encoder must declare its actual LaBSE revision")
    actual = {p.relative_to(directory).as_posix(): sha256_file(p) for p in sorted(directory.rglob("*"))
              if p.is_file() and p.name != "MODEL_IDENTITY.json"}
    if identity.get("files") != actual:
        raise ValueError("Local encoder files differ from its pinned manifest")
    from sentence_transformers import SentenceTransformer
    encoder = SentenceTransformer(str(directory), local_files_only=True, trust_remote_code=False, device="cpu")
    return encoder, identity

def encode_checked(encoder, texts):
    for text in texts:
        ids = encoder.tokenizer(text, add_special_tokens=True, truncation=False)["input_ids"]
        if len(ids) > encoder.max_seq_length:
            raise ValueError("Reference/query exceeds encoder capacity; no semantic prefix truncation")
    vectors = np.asarray(encoder.encode(texts, normalize_embeddings=True, convert_to_numpy=True), dtype=np.float32)
    if vectors.ndim != 2 or not np.isfinite(vectors).all() or np.any(np.linalg.norm(vectors, axis=1) < .99):
        raise ValueError("Invalid normalized semantic embeddings")
    return vectors

def build_index(ctx):
    rows = candidates(ctx, ctx.args.pool)
    encoder, identity = local_encoder(ctx.args.encoder_dir)
    vectors = encode_checked(encoder, [r["bangla_norm"] for r in rows])
    from .features import save_npz
    path = ctx.path("retrieval/embeddings.npz")
    save_npz(path, embeddings=vectors)
    meta = {"pool": ctx.args.pool, "encoder_directory": str(Path(ctx.args.encoder_dir).resolve()),
            "encoder_identity": identity, "rows": rows, "embedding_sha256": sha256_file(path),
            "data_hash": ctx.frozen()["data_hash"], "created_utc": utc()}
    save_json(ctx.path("retrieval/INDEX.json"), meta)
    ctx.record("P12_index", "PASS", candidates=len(rows), encoder_revision=identity["revision"])
    return {"candidates": len(rows), "pool": ctx.args.pool, "encoder_revision": identity["revision"]}

def retrieve(ctx, query=None):
    query = query if query is not None else ctx.args.query
    pool = getattr(ctx.args, "pool", "train")
    rows = candidates(ctx, pool)
    matches = [r for r in rows if norm(query) == r["bangla_norm"]]
    if matches:
        r = min(matches, key=lambda row: int(row["index"]))
        result = {"status": "exact_paired_sentence", "index": r["index"], "score": 1.0,
                  "gloss": r["gloss"], "paired_bangla": r["bangla"], "aliases": [m["index"] for m in matches]}
    else:
        file = ctx.source("retrieval/INDEX.json")
        if not file.exists():
            result = {"status": "semantic_unavailable", "index": None, "score": None,
                      "reason": "Pinned local LaBSE/index unavailable. Exact search remains available."}
        else:
            meta = read_json(file)
            if meta["pool"] != pool or meta["data_hash"] != ctx.frozen()["data_hash"]:
                raise ValueError("Reference index pool/data differs")
            path = ctx.source("retrieval/embeddings.npz")
            if sha256_file(path) != meta["embedding_sha256"]:
                raise ValueError("Reference embeddings changed")
            encoder, identity = local_encoder(meta["encoder_directory"])
            if identity != meta["encoder_identity"]:
                raise ValueError("Reference/query encoder identities differ")
            q = encode_checked(encoder, [norm(query)])[0]
            with np.load(path, allow_pickle=False) as z:
                scores = z["embeddings"] @ q
            ranking = sorted(range(len(scores)), key=lambda i: (-float(scores[i]), int(meta["rows"][i]["index"])))
            i = ranking[0]; r = meta["rows"][i]
            result = {"status": "nearest_semantic_reference_not_ground_truth", "index": r["index"],
                      "score": float(scores[i]), "gloss": r["gloss"], "paired_bangla": r["bangla"],
                      "encoder_revision": identity["revision"], "similarity_calibration": "UNKNOWN"}
    result.update(query=query, pool=pool, synthetic_pairing=True,
                  meaning_validation="NOT_PERFORMED", at=utc())
    save_json(ctx.path(f"retrieval/query_{digest(query)[:16]}.json"), result)
    return result
