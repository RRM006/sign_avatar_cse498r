"""Validation/final prediction export, paired comparisons, subsets and real-data plots."""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import numpy as np
from ..io import sha256_file
from ..models.baselines import b0_mean_motion, b1_retrieve
from ..features.normalize import expand_mask
from ..device import resolve_device
from ..retrieval import unrelated_pool
from .common import MODELS, MOTION_MODELS, SEEDS, digest, norm, read_csv, read_json, save_json, write_csv, utc, yes
from .dataset import Data
from .features import save_npz
from .training import load_run, predict_text, predict_motion
from .metrics import text_scores, motion_scores, average, block_ci, diversity_ratio

def choose_runs(ctx, require_all=True):
    chosen = {}
    for name in MODELS:
        for seed in ctx.config["seeds"]:
            paths = sorted(ctx.source(f"runs/{name}/seed{seed}").glob("*/run.json"))
            candidates = [(p, read_json(p)) for p in paths]
            candidates = [(p, r) for p, r in candidates if r["status"] == "completed" and not r["engineering_check"]]
            if not candidates:
                if require_all:
                    raise ValueError(f"Missing completed non-engineering run: {name} seed {seed}")
                continue
            # Last completed run is explicit; no test score is consulted. A named freeze records it.
            p, run = candidates[-1]
            chosen[f"{name}:{seed}"] = {"path": p.parent.relative_to(ctx.input).as_posix() if p.parent.is_relative_to(ctx.input) else p.parent.relative_to(ctx.out).as_posix(),
                                       "checkpoint_sha256": sha256_file(p.parent / "best.pt"),
                                       "run_sha256": sha256_file(p), "run_id": run["run_id"], "config_hash": run["fingerprints"]["config_hash"]}
    return chosen

def _baseline_predictions(data, rows):
    training = data.rows("train")
    motions = [data.feature(r["sha256"]) for r in training]
    base = b0_mean_motion([d["z"] for d in motions], [expand_mask(d["mask"]) for d in motions])
    b0 = data.std.invert(base)
    out = {"B0": {}, "B1": {}}
    for r in rows:
        out["B0"][r["index"]] = {"x": b0, "guard_hit": False, "source_index": None}
        pool = unrelated_pool(r, training)
        if pool:
            selected = pool[b1_retrieve(r["gloss_norm"].split(), [s["gloss_norm"].split() for s in pool], [int(s["index"]) for s in pool])]
            out["B1"][r["index"]] = {"x": data.feature(selected["sha256"])["x"], "guard_hit": False,
                                    "source_index": selected["index"]}
    return out

def _groups(rows, data=None):
    groups = {"overall": rows, **{kind: [r for r in rows if r["sentence_type"] == kind]
                                  for kind in ("expanded", "same_as_gloss")}}
    if data is not None:
        cuts = data.policy["train_duration_quartiles"]
        for b in range(4):
            groups[f"duration_train_quartile_{b+1}"] = [r for r in rows if int(np.searchsorted(cuts, int(r["frames"]) / data.ctx.config["fps"])) == b]
        for level in ("low", "high"):
            groups[f"hand_coverage_{level}"] = [r for r in rows if (float(r.get("hand_coverage", 0)) < .8) == (level == "low")]
        groups["lexical_oov"] = [r for r in rows if int(r.get("lexical_oov", 0)) > 0]
        groups["no_lexical_oov"] = [r for r in rows if int(r.get("lexical_oov", 0)) == 0]
        groups["interpolated_hands"] = [r for r in rows if float(r.get("interpolated", 0)) > 0]
        groups["no_interpolated_hands"] = [r for r in rows if float(r.get("interpolated", 0)) == 0]
        for level, lo, hi in (("short", 0, 4), ("medium", 4, 9), ("long", 9, float("inf"))):
            groups[f"gloss_length_{level}"] = [r for r in rows if lo <= len(r["gloss_norm"].split()) < hi]
    return groups

def _text_intervals(ctx, rows, predictions, model, unit, split):
    """Corpus scores recomputed per sampled block, then averaged across frozen seeds."""
    result = []
    config = ctx.config["bootstrap"]
    for subset, selected in _groups(rows).items():
        groups = defaultdict(list)
        for r in selected: groups[r["block_id"]].append(r)
        names = sorted(groups)
        if not names: continue
        rng = np.random.default_rng(config["seed"])
        draws = defaultdict(list)
        for _ in range(config["replicates"]):
            sample = [r for key in rng.choice(names, len(names), replace=True) for r in groups[key]]
            scores = [text_scores(sample, p) for p in predictions]
            for metric in ("wer", "bleu4", "chrf"):
                draws[metric].append(average(s[metric] for s in scores))
        actual = [text_scores(selected, p) for p in predictions]
        tail = (100 - config["confidence"]) / 2
        for metric in draws:
            result.append({"model": model, "unit": unit, "subset": subset, "metric": metric,
                           "estimate": average(s[metric] for s in actual),
                           "low": float(np.percentile(draws[metric], tail)), "high": float(np.percentile(draws[metric], 100-tail)),
                           "seed_sd": float(np.std([s[metric] for s in actual], ddof=1)) if len(actual) > 1 else None,
                           "seeds": len(predictions), "blocks": len(names), "items": len(selected),
                           "replicates": config["replicates"], "confidence": config["confidence"], "input_origin": "synthetic"})
    return result

def evaluate_text_runs(ctx, split="val", final=False, frozen=None):
    data = Data(ctx, allow_test=final); rows = data.rows(split, text=True, final=final)
    device, _ = resolve_device(ctx.args.device)
    runs = frozen["runs"] if frozen else choose_runs(ctx, require_all=False)
    results, predictions, intervals = [], {}, []
    copy_pred = {r["index"]: r["bangla_norm"] for r in rows}
    for subset, selected in _groups(rows).items():
        results.append({"model": "copy", "seed": "", "subset": subset, "input_origin": "synthetic",
                        "unit": "unique normalized gloss", **text_scores(selected, copy_pred)})
    for seed in ctx.config["seeds"]:
        key = f"model_a:{seed}"
        if key not in runs:
            continue
        model, meta = load_run(ctx, ctx.source(runs[key]["path"]), data, device)
        records = {r["index"]: predict_text(model, data, r, device) for r in rows}
        predicted = {i: " ".join(p["tokens"]) for i, p in records.items()}
        predictions[str(seed)] = predicted
        for subset, selected in _groups(rows).items():
            results.append({"model": "model_a", "seed": seed, "subset": subset, "input_origin": "synthetic",
                            "unit": "unique normalized gloss", "guard_hits": sum(records[r["index"]]["guard_hit"] for r in selected),
                            **text_scores(selected, predicted)})
    intervals.extend(_text_intervals(ctx, rows, [copy_pred], "copy", "unique normalized gloss", split))
    if predictions:
        intervals.extend(_text_intervals(ctx, rows, list(predictions.values()), "model_a", "unique normalized gloss", split))
    # Secondary row-weighted corpus scores preserve every original Index alias.
    aliases = ctx.rows(split, final=final)
    representatives = {r["gloss_norm"]: r["index"] for r in rows}
    for model_name, seed_predictions in (("copy", {"": copy_pred}), ("model_a", predictions)):
        for seed, pred in seed_predictions.items():
            if model_name == "copy":
                alias_pred = {r["index"]: r["bangla_norm"] for r in aliases}
            else:
                model, _ = load_run(ctx, ctx.source(runs[f"model_a:{seed}"]["path"]), data, device)
                cache = {r["bangla_norm"]: pred[r["index"]] for r in rows}
                for r in aliases:
                    if r["bangla_norm"] not in cache:
                        cache[r["bangla_norm"]] = " ".join(predict_text(model, data, r, device)["tokens"])
                alias_pred = {r["index"]: cache[r["bangla_norm"]] for r in aliases}
            for subset, selected in _groups(aliases).items():
                results.append({"model": model_name, "seed": seed, "subset": subset, "input_origin": "synthetic",
                                "unit": "original row weighted", **text_scores(selected, alias_pred)})
    folder = ctx.path(f"eval/{split}")
    write_csv(folder / "text_by_type.csv", results)
    save_json(folder / "text_predictions.json", predictions)
    write_csv(folder / "text_confidence_intervals.csv", intervals)
    return results, predictions

def evaluate_motion_runs(ctx, split="val", final=False, frozen=None, baselines_only=False):
    data = Data(ctx, allow_test=final); rows = data.rows(split, final=final)
    for row in rows:
        feature = data.feature(row["sha256"])
        row["hand_coverage"] = float(feature["mask"][:, 1:3].mean())
        row["interpolated"] = float(feature["interp"].mean())
        row["lexical_oov"] = sum(t not in data.gloss.stoi for t in row["gloss_norm"].split())
    runs = frozen["runs"] if frozen else choose_runs(ctx, require_all=False)
    device, _ = resolve_device(ctx.args.device)
    predictions = {(b, ""): p for b, p in _baseline_predictions(data, rows).items()}
    for name in MOTION_MODELS if not baselines_only else ():
        for seed in ctx.config["seeds"]:
            key = f"{name}:{seed}"
            if key not in runs:
                continue
            model, meta = load_run(ctx, ctx.source(runs[key]["path"]), data, device)
            predictions[(name + "_oracle", str(seed))] = {
                r["index"]: predict_motion(model, data, r, device) for r in rows}
            a_key = f"model_a:{seed}"
            if a_key in runs:
                front, _ = load_run(ctx, ctx.source(runs[a_key]["path"]), data, device)
                e2e = {}
                for r in rows:
                    gloss = " ".join(predict_text(front, data, r, device)["tokens"])
                    if gloss.strip():
                        e2e[r["index"]] = predict_motion(model, data, r, device, gloss=gloss)
                predictions[(name + "_e2e", str(seed))] = e2e
    table, summary = [], []
    folder = ctx.path(f"eval/{split}")
    lookup = {r["index"]: r for r in rows}
    for (model, seed), outputs in predictions.items():
        per_model, references, generated = [], [], []
        for r in rows:
            item = {"model": model, "seed": seed, "index": r["index"], "block_id": r["block_id"],
                    "sentence_type": r["sentence_type"], "gloss_tokens": len(r["gloss_norm"].split()),
                    "hand_coverage": r["hand_coverage"], "interpolated": r["interpolated"],
                    "lexical_oov": r["lexical_oov"],
                    "available": r["index"] in outputs}
            if not item["available"]:
                item["unavailable_reason"] = "no_unrelated_candidate" if model == "B1" else "empty_predicted_gloss"
                per_model.append(item); continue
            p = outputs[r["index"]]; reference = data.feature(r["sha256"])
            item.update(motion_scores(p["x"], reference["x"], reference["mask"], ctx.config["fps"]),
                        guard_hit=p["guard_hit"], source_oov=p.get("source_oov", 0), source_index=p.get("source_index"))
            per_model.append(item); references.append(reference["x"]); generated.append(p["x"])
            save_npz(folder / f"predictions/{model}/seed{seed or 'none'}/{r['index']}.npz",
                     x=p["x"], meta=np.array(__import__("json").dumps({k: v for k, v in p.items() if k not in ("x", "z")})))
        numeric = sorted({k for r in per_model for k, v in r.items() if isinstance(v, (int, float)) and not isinstance(v, bool)})
        for subset, selected in _groups(rows, data).items():
            ids = {r["index"] for r in selected}
            take = [r for r in per_model if r["index"] in ids]
            summary.append({"model": model, "seed": seed, "subset": subset, "n_total": len(take),
                            "n_available": sum(r["available"] for r in take),
                            "diversity_ratio": diversity_ratio(generated, references) if subset == "overall" else None,
                            **{key: average(r.get(key) for r in take) for key in numeric}})
        table.extend(per_model)
    write_csv(folder / "motion_per_item.csv", table)
    write_csv(folder / "motion_by_type_seed.csv", summary)
    # Sentence-balanced secondary estimates: each normalized Names label has one equal vote.
    balanced = []
    for model, seed in predictions:
        items = [r for r in table if r["model"] == model and r["seed"] == seed]
        groups = defaultdict(list)
        for item in items: groups[lookup[item["index"]]["gloss_norm"]].append(item)
        keys = sorted({k for r in items for k, v in r.items() if isinstance(v, (int, float)) and not isinstance(v, bool)})
        balanced.append({"model": model, "seed": seed, "unit": "equal normalized Names labels", "labels": len(groups),
                         **{k: average(average(r.get(k) for r in group) for group in groups.values()) for k in keys}})
    write_csv(folder / "motion_sentence_balanced.csv", balanced)
    save_json(folder / "METRIC_DEFINITIONS.json", {
        "body": "shoulder-width normalized; time-normalized MPJPE",
        "hands": "wrist-relative MediaPipe-derived millimetres, not calibrated mocap",
        "face": "blendshape MAE", "head": "wrapped angular MAE degrees",
        "derivatives": "native predicted/reference grids, consecutive valid windows; fps^order",
        "hand_energy": "body-wrist velocity squared; finger-shape energy separate",
        "coverage": "Unavailable B1/e2e predictions excluded with denominators; not zero error",
        "back_translation": "NOT_RUN: no independently validated BdSL evaluator"})
    return table, summary

def comparison(ctx, split):
    rows = read_csv(ctx.path(f"eval/{split}/motion_per_item.csv"))
    metrics = ("mpjpe_body_sw", "mpjpe_lhand_mm", "mpjpe_rhand_mm", "dtw_body_sw", "dtw_lhand_mm", "dtw_rhand_mm",
               "duration_error_s", "velocity_body_ratio", "jerk_body_ratio", "wrist_energy_ratio",
               "finger_energy_lhand_ratio", "finger_energy_rhand_ratio", "face_blendshape_mae", "head_angle_mae_deg")
    by = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        by[r["model"]][r["seed"]][r["index"]] = r
    output = []
    cfg = ctx.config["bootstrap"]
    for model, seeds in by.items():
        ids = sorted({i for items in seeds.values() for i in items}, key=int)
        for metric in metrics:
            values = [average(float(items[i][metric]) if items.get(i, {}).get(metric) not in (None, "") else None
                              for items in seeds.values()) for i in ids]
            blocks = [next(items[i]["block_id"] for items in seeds.values() if i in items) for i in ids]
            ci = block_ci(values, blocks, replicates=cfg["replicates"], confidence=cfg["confidence"], seed=cfg["seed"])
            seed_means = [average(float(r[metric]) for r in items.values() if r.get(metric) not in (None, "")) for items in seeds.values()]
            output.append({"model": model, "metric": metric, "seed_count": len(seeds),
                           "seed_sd": float(np.std([v for v in seed_means if v is not None], ddof=1)) if len(seeds) > 1 and all(v is not None for v in seed_means) else None,
                           **ci})
    write_csv(ctx.path(f"eval/{split}/comparison.csv"), output)
    # Paired differences retain the same item/seed membership before block resampling.
    paired = []
    for model in [m for m in by if m.endswith("_oracle")]:
        for baseline in ("B0", "B1"):
            for metric in metrics[:6]:
                left = {i: average(float(v[i][metric]) if v.get(i, {}).get(metric) not in (None, "") else None for v in by[model].values())
                        for i in {i for v in by[model].values() for i in v}}
                right_rows = next(iter(by[baseline].values()))
                ids = [i for i, value in left.items() if value is not None and right_rows.get(i, {}).get(metric) not in (None, "")]
                delta = [left[i] - float(right_rows[i][metric]) for i in ids]
                blocks = [right_rows[i]["block_id"] for i in ids]
                paired.append({"model": model, "baseline": baseline, "metric": metric,
                               **block_ci(delta, blocks, replicates=cfg["replicates"], confidence=cfg["confidence"], seed=cfg["seed"])})
    write_csv(ctx.path(f"eval/{split}/paired_differences.csv"), paired, ["model", "baseline", "metric", "estimate", "low", "high", "blocks", "items", "replicates", "confidence", "unit"])
    plots(ctx, split, output)
    return output

def plots(ctx, split, comparison_rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    folder = ctx.path(f"eval/{split}/figures"); folder.mkdir(parents=True, exist_ok=True)
    for metric in ("mpjpe_body_sw", "mpjpe_lhand_mm", "mpjpe_rhand_mm", "duration_error_s", "wrist_energy_ratio"):
        take = [r for r in comparison_rows if r["metric"] == metric and r["estimate"] is not None]
        if not take: continue
        fig, ax = plt.subplots(figsize=(max(7, len(take) * .9), 4))
        y = [r["estimate"] for r in take]
        ax.bar([r["model"] for r in take], y, color="#526d82")
        ax.errorbar(range(len(take)), y, yerr=[[max(0, r["estimate"] - r["low"]) for r in take], [max(0, r["high"] - r["estimate"]) for r in take]], fmt="none", color="black", capsize=3)
        ax.set_ylabel(metric); ax.tick_params(axis="x", rotation=30); ax.set_title(f"{split}: block-bootstrap intervals")
        fig.tight_layout(); fig.savefig(folder / f"{metric}.png", dpi=180); plt.close(fig)
    items = read_csv(ctx.path(f"eval/{split}/motion_per_item.csv"))
    for xkey, ykey in (("gt_frames", "pred_frames"), ("gt_frames", "mpjpe_body_sw"), ("hand_coverage", "mpjpe_lhand_mm")):
        fig, ax = plt.subplots(figsize=(7, 4))
        for model in sorted({r["model"] for r in items}):
            selected = [r for r in items if r["model"] == model and r.get(xkey) not in (None, "") and r.get(ykey) not in (None, "")]
            if selected: ax.scatter([float(r[xkey]) for r in selected], [float(r[ykey]) for r in selected], s=8, alpha=.35, label=model)
        ax.set(xlabel=xkey, ylabel=ykey); ax.legend(fontsize=6); fig.tight_layout()
        fig.savefig(folder / f"{xkey}_vs_{ykey}.png", dpi=180); plt.close(fig)
    for p in sorted(ctx.path("runs").glob("*/*/*/curves.csv")):
        curves = read_csv(p)
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.plot([int(r["epoch"]) for r in curves], [float(r["validation_score"]) for r in curves], label="validation selection")
        ax.set(xlabel="epoch", ylabel="declared selection score", title=p.parent.name); ax.legend()
        fig.tight_layout(); fig.savefig(folder / f"learning_{p.parent.name}.png", dpi=150); plt.close(fig)
    text_file = ctx.path(f"eval/{split}/text_by_type.csv")
    if text_file.exists():
        text = [r for r in read_csv(text_file) if r["unit"] == "unique normalized gloss"]
        for metric in ("wer", "bleu4", "chrf"):
            fig, ax = plt.subplots(figsize=(8, 4))
            labels, values = [], []
            for model in ("copy", "model_a"):
                for subset in ("overall", "expanded", "same_as_gloss"):
                    take = [r for r in text if r["model"] == model and r["subset"] == subset and r.get(metric) not in (None, "")]
                    if take:
                        labels.append(f"{model}\n{subset}"); values.append(average(float(r[metric]) for r in take))
            ax.bar(labels, values); ax.set_ylabel(metric); ax.set_title("Synthetic input: copy-sensitive text comparison")
            ax.tick_params(axis="x", labelsize=8); fig.tight_layout()
            fig.savefig(folder / f"text_{metric}.png", dpi=150); plt.close(fig)

def validate_study(ctx):
    runs = choose_runs(ctx, require_all=True)
    evaluate_text_runs(ctx, "val", frozen={"runs": runs})
    evaluate_motion_runs(ctx, "val", frozen={"runs": runs})
    result = comparison(ctx, "val")
    ctx.record("P10_validation", "PASS", runs=runs, comparison_rows=len(result))
    return result
