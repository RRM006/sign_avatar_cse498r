"""Lazy full-clip datasets, train vocabularies, frame-budget buckets and native free inference."""
from __future__ import annotations
from functools import lru_cache
import numpy as np
import torch
from ..models.text2gloss import Vocab, SPECIALS
from ..features.normalize import Standardizer, expand_mask
from .features import load_feature
from .common import read_json, yes, digest

def vocab_from_tokens(tokens):
    v = Vocab([])
    v.itos = list(tokens)
    if v.itos[:len(SPECIALS)] != SPECIALS:
        raise ValueError("Vocabulary special tokens differ from the stored contract")
    v.stoi = {t: i for i, t in enumerate(v.itos)}
    return v

class Data:
    def __init__(self, ctx, *, allow_test=False):
        self.ctx = ctx
        if allow_test and not getattr(ctx, "_final_access", False):
            raise ValueError("A consumed final-attempt context is required")
        allowed = [r for s in (("train", "val", "test") if allow_test else ("train", "val"))
                   for r in ctx.rows(s, final=allow_test)]
        self.allowed_hashes = {r["sha256"] for r in allowed}
        self.expected_hashes = {r["sha256"]: r["feature_sha256"] for r in allowed}
        info = read_json(ctx.source("preprocessing/PREPROCESS.json"))
        if digest({k: v for k, v in info.items() if k != "preprocess_hash"}) != info["preprocess_hash"]:
            raise ValueError("Preprocessing contract changed")
        from ..io import sha256_file
        if sha256_file(ctx.source("preprocessing/standardizer.npz")) != info["standardizer_hash"]:
            raise ValueError("Stored standardizer hash differs")
        with np.load(ctx.source("preprocessing/standardizer.npz"), allow_pickle=False) as z:
            self.std = Standardizer(z["mean"], z["sd"])
        v = read_json(ctx.source("preprocessing/vocab.json"))
        self.gloss, self.bangla = vocab_from_tokens(v["gloss"]), vocab_from_tokens(v["bangla"])
        self.policy = read_json(ctx.source("preprocessing/LENGTH_POLICY.json"))
        if digest(v) != info["vocab_hash"] or digest(self.policy) != info["length_policy_hash"]:
            raise ValueError("Vocabulary/length policy differs from its training contract")
    def rows(self, split, *, text=False, final=False):
        rows = self.ctx.rows(split, final=final, canonical=not text)
        return [r for r in rows if yes(r["model_a_rep"])] if text else rows
    def encode(self, text, vocab):
        tokens = text.split()
        if not tokens or len(tokens) > self.policy["source_token_guard"]:
            raise ValueError("Input is empty or exceeds the explicit source token guard; it was not truncated")
        return vocab.encode(tokens)
    # Holds every train/validation clip (about 2 GB for the full set): each epoch reads them from
    # memory instead of re-reading and re-hashing ~2,800 files. Speed only; results are identical.
    @lru_cache(maxsize=4096)
    def feature(self, sha):
        if sha not in self.allowed_hashes:
            raise ValueError("Feature is outside the permitted train/validation/final population")
        from ..io import sha256_file
        path = self.ctx.source(f"features/by_sha/{sha}.npz")
        if sha256_file(path) != self.expected_hashes[sha]:
            raise ValueError("Feature bytes differ from the frozen training contract")
        data = load_feature(path)
        data["z"] = self.std.apply(data["x"], data["mask"])
        return data
    def motion_batch(self, rows, device):
        seq = [self.encode(r["gloss_norm"], self.gloss) for r in rows]
        features = [self.feature(r["sha256"]) for r in rows]
        lengths = torch.tensor([len(d["x"]) for d in features], device=device)
        tokens = torch.zeros(len(rows), max(map(len, seq)), dtype=torch.long, device=device)
        target = torch.zeros(len(rows), int(lengths.max()), 208, device=device)
        masks = torch.zeros_like(target, dtype=torch.bool)
        for b, (ids, d) in enumerate(zip(seq, features)):
            tokens[b, :len(ids)] = torch.tensor(ids, device=device)
            target[b, :len(d["x"])] = torch.as_tensor(d["z"], device=device)
            masks[b, :len(d["x"])] = torch.as_tensor(expand_mask(d["mask"]), device=device)
        return tokens, lengths, target, masks
    def text_batch(self, rows, device):
        from ..models.text2gloss import BOS, EOS
        src = [self.encode(r["bangla_norm"], self.bangla) for r in rows]
        tgt = [self.gloss.encode(r["gloss_norm"].split()) + [EOS] for r in rows]
        if max(map(len, tgt)) > self.policy["output_token_guard"]:
            raise ValueError("Training text target exceeds explicit decoder capacity; no silent clipping")
        x = torch.zeros(len(rows), max(map(len, src)), dtype=torch.long, device=device)
        y = torch.zeros(len(rows), max(map(len, tgt)), dtype=torch.long, device=device)
        y_in = y.clone()
        for i, (a, b) in enumerate(zip(src, tgt)):
            x[i, :len(a)] = torch.tensor(a, device=device)
            y[i, :len(b)] = torch.tensor(b, device=device)
            y_in[i, :len(b)] = torch.tensor([BOS] + b[:-1], device=device)
        return x, torch.tensor(list(map(len, src)), device=device), y_in, y

def batches(rows, config, generator, *, text=False):
    """Shuffle similar-length buckets. Every item appears once; no frame/sentence cropping."""
    order = torch.randperm(len(rows), generator=generator).tolist()
    result = []
    for start in range(0, len(order), 128):
        bucket = sorted(order[start:start + 128],
                        key=lambda i: len(rows[i]["bangla_norm"].split()) if text else int(rows[i]["frames"]))
        group, maximum = [], 0
        for i in bucket:
            n = len(rows[i]["bangla_norm"].split()) if text else int(rows[i]["frames"])
            if group and (len(group) >= config["physical_batch"]
                          or (not text and max(maximum, n) * (len(group) + 1) > config["frame_budget"])):
                result.append(group)
                group, maximum = [], 0
            group.append(i)
            maximum = max(maximum, n)
        if group:
            result.append(group)
    return result
