"""P11 metric definitions in explicit units, native derivatives and leakage-block bootstrap."""
from __future__ import annotations
import itertools
import numpy as np
from ..features.normalize import PARTS, WRISTS
from ..eval.motion_metrics import resample, dtw_cost
from ..eval.text_metrics import wer, bleu_chrf, exact_match
from .common import norm

def average(values):
    x = np.asarray([v for v in values if v is not None], dtype=float)
    x = x[np.isfinite(x)]
    return float(x.mean()) if len(x) else None

def text_scores(rows, predictions):
    if not rows:
        return {"n": 0, "wer": None, "bleu4": None, "chrf": None}
    refs = [r["gloss_norm"].split() for r in rows]
    hyps = [norm(predictions[r["index"]]).split() for r in rows]
    return {"n": len(rows), "wer": wer(refs, hyps), "exact_match": exact_match(refs, hyps), **bleu_chrf(refs, hyps)}

def derivative_amount(x, valid, order, fps):
    if len(x) <= order:
        return None
    keep = np.logical_and.reduce([valid[k:len(valid) - order + k] for k in range(order + 1)])
    diff = np.diff(x, n=order, axis=0) * fps ** order
    return float(np.linalg.norm(diff[keep], axis=-1).mean()) if keep.any() else None

def energy(x, valid, fps):
    if len(x) < 2:
        return None
    keep = valid[1:] & valid[:-1]
    diff = np.diff(x, axis=0) * fps
    return float((diff[keep] ** 2).sum(-1).mean()) if keep.any() else None

def ratio(a, b):
    return a / b if a is not None and b is not None and b > 0 else None

def motion_scores(pred, target, mask, fps, *, dtw=True):
    if len(pred) < 2 or not np.isfinite(pred).all():
        raise ValueError("Invalid predicted native motion")
    aligned = resample(pred, len(target))
    out = {"pred_frames": len(pred), "gt_frames": len(target),
           "duration_error_s": abs(len(pred) - len(target)) / fps}
    for j, part in enumerate(PARTS):
        keep = mask[:, j].astype(bool)
        out[f"coverage_{part}"] = float(keep.mean())
        if part == "face":
            out["face_blendshape_mae"] = float(np.abs(aligned[keep, 153:205] - target[keep, 153:205]).mean()) if keep.any() else None
            angles = np.abs((aligned[keep, 205:208] - target[keep, 205:208] + 180) % 360 - 180)
            out["head_angle_mae_deg"] = float(angles.mean()) if keep.any() else None
            continue
        p = pred[:, PARTS[part]].reshape(len(pred), -1, 3)
        g = target[:, PARTS[part]].reshape(len(target), -1, 3)
        a = aligned[:, PARTS[part]].reshape(len(target), -1, 3)
        scale = 1000 if part != "body" else 1
        suffix = "mm" if part != "body" else "sw"
        out[f"mpjpe_{part}_{suffix}"] = float(np.linalg.norm(a[keep] - g[keep], axis=-1).mean() * scale) if keep.any() else None
        if dtw:
            costs = np.linalg.norm(p[:, None] - g[None, keep], axis=-1).mean(-1) * scale
            out[f"dtw_{part}_{suffix}"] = dtw_cost(costs) if keep.any() else None
        if part == "body":
            pred_valid = np.ones(len(pred), dtype=bool)
            for order, name in ((1, "velocity_body"), (3, "jerk_body")):
                pv, gv = derivative_amount(p, pred_valid, order, fps), derivative_amount(g, keep, order, fps)
                out[f"{name}_pred"] = pv; out[f"{name}_reference"] = gv
                out[f"{name}_ratio"] = ratio(pv, gv)
            out["wrist_energy_ratio"] = ratio(energy(p[:, list(WRISTS)], pred_valid, fps),
                                              energy(g[:, list(WRISTS)], keep, fps))
        else:
            out[f"finger_energy_{part}_ratio"] = ratio(energy(p, np.ones(len(pred), bool), fps), energy(g, keep, fps))
    return out

def diversity_ratio(predictions, references):
    if len(predictions) < 2:
        return None
    p = [resample(x[:, :27], 32).reshape(-1) for x in predictions]
    g = [resample(x[:, :27], 32).reshape(-1) for x in references]
    upper = list(itertools.combinations(range(len(p)), 2))
    a = np.mean([np.linalg.norm(p[i] - p[j]) for i, j in upper])
    b = np.mean([np.linalg.norm(g[i] - g[j]) for i, j in upper])
    return float(a / b) if b > 0 else None

def block_ci(values, blocks, *, replicates=2000, confidence=95, seed=1729):
    """Resample whole connected blocks, keeping every item/paired comparison in a sampled block."""
    groups = {}
    for i, (value, block) in enumerate(zip(values, blocks, strict=True)):
        if value is not None and np.isfinite(value):
            groups.setdefault(block, []).append(float(value))
    names = sorted(groups)
    if not names:
        return {"estimate": None, "low": None, "high": None, "blocks": 0, "items": 0}
    rng = np.random.default_rng(seed)
    draws = []
    for _ in range(replicates):
        selected = rng.choice(names, len(names), replace=True)
        draws.append(float(np.mean([v for name in selected for v in groups[name]])))
    tail = (100 - confidence) / 2
    return {"estimate": float(np.mean([v for x in groups.values() for v in x])),
            "low": float(np.percentile(draws, tail)), "high": float(np.percentile(draws, 100 - tail)),
            "blocks": len(names), "items": sum(map(len, groups.values())), "replicates": replicates,
            "confidence": confidence, "unit": "connected leakage block"}
