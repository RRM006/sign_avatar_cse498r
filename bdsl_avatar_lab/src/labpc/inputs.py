"""Preparation step 1 ("inputs"): everything the study needs from FinalSheet2.xlsx, made on this PC.

The Lab PC starts from two things only: the raw videos and FinalSheet2.xlsx. This step writes, inside
the workspace (never next to the source files):

  inputs/pairs.xlsx    Index, Gloss (Names), Bangla_Sentence, Sentence_Type: one Bangla input sentence
                       for every row, made by src/labpc/sentences.py (same meaning -> same sentence).
  inputs/draft.csv     Index, Split, Block_ID, Prior_Exposure, Review_Flags: no fixed split. Block_ID
                       links near-duplicate meanings; Prior_Exposure marks videos that earlier
                       experiments used (config/prior_exposure.yaml), which never go to the test set.
  inputs/INPUTS.json   what was used and what came out (counts, fingerprints).

The research pipeline then reads these files (steps pairs -> manifest -> split ...). The split itself
is made in the split step on this PC. Running this step again with the same FinalSheet2 gives the same
files; if anything that defines them changes after the data freeze, it stops (use a new workspace).
"""
from __future__ import annotations

import os
from pathlib import Path

import yaml

from bdsl.full.common import digest, save_json, write_csv
from bdsl.io import sha256_file

from . import sentences
from .common import read_json, say

PAIRS = "inputs/pairs.xlsx"
DRAFT = "inputs/draft.csv"
INFO = "inputs/INPUTS.json"
EXPOSURE_FILE = "config/prior_exposure.yaml"


def use(ctx):
    """Point this run's dataset settings at the inputs made in the workspace."""
    d = ctx.settings["dataset"]
    d["paired_workbook"] = str(ctx.path(PAIRS))
    d["draft_split"] = str(ctx.path(DRAFT))
    d["review_sample"] = str(ctx.path("inputs/no_review_sample.csv"))   # optional file, never made here
    return ctx


def prior_exposure(root: Path) -> list[str]:
    """Index numbers (as text) of the videos earlier experiments used."""
    path = Path(root) / EXPOSURE_FILE
    if not path.is_file():
        raise ValueError(f"{path} is missing. Copy the complete bdsl_avatar_lab folder again.")
    raw = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("indexes")
    flat = [i for part in (raw or []) for i in (part if isinstance(part, list) else [part])]
    if not flat or not all(isinstance(i, int) and not isinstance(i, bool) and i >= 0 for i in flat):
        raise ValueError(f"{path} must list whole Index numbers under 'indexes'. Copy bdsl_avatar_lab again.")
    return sorted({str(i) for i in flat}, key=int)


def build(ctx) -> dict:
    source = Path(ctx.settings["dataset"]["source_workbook"])
    if not source.is_file():
        raise ValueError(f"FinalSheet2.xlsx was not found at {source}. Copy the complete bdsl_avatar_lab folder again "
                         "(it ships in data/metadata).")
    source_sha = sha256_file(source)
    rows = sentences.read_finalsheet(source)
    generated = sentences.generate(rows)
    exposure = prior_exposure(ctx.root)
    unknown = sorted(set(exposure) - {r["index"] for r in rows}, key=int)
    if unknown:
        raise ValueError(f"{EXPOSURE_FILE} lists Index numbers that are not in FinalSheet2: {unknown[:10]}")
    subset_split = {}
    marker = ctx.path("SUBSET.json")
    if marker.is_file():
        info = read_json(marker)
        subset_split = {**{str(i): "train" for i in info.get("train", [])}, **{str(i): "val" for i in info.get("val", [])}}
    identity = digest({"finalsheet_sha256": source_sha, "sentences": generated["fingerprint"],
                       "related_groups": generated["related_groups"], "prior_exposure": exposure,
                       "subset_split": subset_split})
    pairs_path, draft_path, info_path = ctx.path(PAIRS), ctx.path(DRAFT), ctx.path(INFO)
    if info_path.is_file():
        old = read_json(info_path)
        if old.get("identity") == identity and pairs_path.is_file() and draft_path.is_file():
            say("Model A input sentences and split inputs are unchanged.")
            return {k: v for k, v in old.items() if k in ("status", "rows", "meanings", "identity")}
        if ctx.path("data/DATA_FREEZE.json").is_file():
            raise ValueError("FinalSheet2.xlsx, the sentence rules or config/prior_exposure.yaml changed after this "
                             "workspace was prepared and frozen. Prepare a new workspace instead "
                             "(see docs/TROUBLESHOOTING.md, 'Inputs changed').")
    block = {}
    for n, keys in enumerate(generated["related_groups"], 1):
        for key in keys:
            block[key] = f"near_duplicate_meanings_{n}"
    exposed = set(exposure)
    pairs_path.parent.mkdir(parents=True, exist_ok=True)
    _write_pairs(pairs_path, generated["rows"])
    write_csv(draft_path, [{"Index": t["index"], "Split": subset_split.get(t["index"], ""),
                            "Block_ID": block.get(sentences.canonical(t["gloss"]), ""),
                            "Prior_Exposure": "true" if t["index"] in exposed else "false",
                            "Review_Flags": ";".join(t["flags"])} for t in generated["rows"]],
              ["Index", "Split", "Block_ID", "Prior_Exposure", "Review_Flags"])
    summary = {"status": "PASS", "rows": len(rows), "meanings": generated["stats"]["meanings"], "identity": identity,
               "finalsheet": source.name, "finalsheet_sha256": source_sha,
               "finalsheet_is_owner_confirmed": source_sha == sentences.EXPECTED_FINALSHEET_SHA256,
               "sentence_rules": sentences.VERSION, "sentences_fingerprint": generated["fingerprint"],
               "sentences_as_tested": generated["fingerprint"] == sentences.EXPECTED_FINGERPRINT,
               "stats": generated["stats"],
               "near_duplicate_meaning_groups": [sorted({t["index"] for t in generated["rows"]
                                                         if sentences.canonical(t["gloss"]) in set(keys)}, key=int)
                                                 for keys in generated["related_groups"]],
               "prior_exposure_videos": len(exposure),
               "prior_exposure_rows": sum(r["index"] in exposed for r in rows),
               "engineering_subset_split": subset_split or None,
               "meaning": ("Bangla input sentences are made automatically from each meaning (no human writing or "
                           "review). They never add words that are not in the meaning; same_as_gloss rows keep "
                           "the meaning's own words.")}
    save_json(info_path, summary)
    ctx.record("P01_inputs", "PASS", **{k: v for k, v in summary.items() if isinstance(v, (str, int, bool))})
    say(f"Model A input sentences: {summary['meanings']} meanings, {summary['rows']} rows "
        f"({generated['stats']['expanded_rows']} expanded, {generated['stats']['same_as_gloss_rows']} same as the meaning); "
        f"{len(exposure)} videos used by earlier experiments are kept out of the test set.")
    return {k: v for k, v in summary.items() if k in ("status", "rows", "meanings", "identity")}


def _write_pairs(path: Path, table) -> None:
    import openpyxl
    book = openpyxl.Workbook()
    sheet = book.active
    sheet.title = "Paired"
    sheet.append(["Index", "Gloss (Names)", "Bangla_Sentence", "Sentence_Type"])
    for t in table:
        sheet.append([int(t["index"]), t["gloss"], t["sentence"], t["type"]])
    tmp = path.with_name(path.name + ".tmp")
    book.save(tmp)
    os.replace(tmp, path)
