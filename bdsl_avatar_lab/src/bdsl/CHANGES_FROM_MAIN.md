# Changes from the main project's code

`bdsl_avatar_lab/src/bdsl` started as a copy of the main project's `src/bdsl` (only the modules the full study
needs), taken on 2026-12-14 from commit `69ccd8b`. The SHA-256 of every copied original is in
[COPIED_FROM_MAIN.json](COPIED_FROM_MAIN.json). The main project's own `src/bdsl` was **not changed**.

`tests/test_portable.py` fails if a file in `bdsl_avatar_lab/src/bdsl` differs from its copied original and is
not listed below, so this list stays complete.

Labels: **engineering** = no effect on the research method; **identity** = changes which code or
settings define a trained model; **behaviour** = visible behaviour change, explained.

## Not copied (not needed on the Lab PC)

The pilot50/kaggle400 code, the old CLI (`cli.py`), `config.py`, `env.py`, `data/{manifest,pilot,split,groups,kaggle400}.py`,
`eval/{bootstrap,kaggle400_eval}.py`, `features/qc.py`, `models/train_*.py`, `text/*`, `avatar/demo*.py`,
`full/packaging.py` (Kaggle packaging) and `full/ui.py` (optional Gradio).

## Removed after copying

- `full/rendering.py` — the localhost viewer/infer code used repository paths and the old comparison
  page. Replaced by `src/labpc/inference.py`, `src/labpc/server.py` and `web/app/` (same model calls,
  same `build_motion` retargeting). Listed as `` `bdsl/full/rendering.py` ``.

## Changed files

| File | Change | Label |
|---|---|---|
| `bdsl/paths.py` | The root is the folder whose `pyproject.toml` names `bdsl-lab-pc`; env var `BDSL_LAB_ROOT`. | engineering |
| `bdsl/settings.py` (new) | Reads `config/lab_pc.yaml` (paths, hardware) and `config/study.yaml`; validates values with plain messages; copies only the memory knobs `physical_batch`, `frame_budget`, `validation_batch` into the study config; refuses a physical batch larger than the study's effective batch. 2026-12-15: validates `hardware.gpu` (`auto` or a GPU number); it is not copied into the study config. 2026-12-17 (owner decision): the default `split_policy` is `recompute`, because the Lab PC makes the split itself; `src/labpc/inputs.py` points `paired_workbook` and `draft_split` at the inputs it makes in the workspace from FinalSheet2.xlsx. | engineering (split: owner decision) |
| `bdsl/full/common.py` | `Context` takes the workspace from the settings (default `workspace/`), refuses source/data folders as output, loads the engineering-subset marker. Adds `MOTION_LABELS`. | engineering |
| `bdsl/full/data.py` | Spreadsheet paths come from the settings. Video discovery report (missing / extra / nested / unexpected files) before anything else. Parallel hashing/probing threads. Deterministic manifest column order. Comparison of video bytes with the frozen reference manifest. **Split policy**: `frozen_reference` keeps the frozen research split and reports (never fixes) new leakage evidence; `recompute` is the original algorithm. Empty review tables keep their columns. 2026-12-15: the frozen reference folder is `data/research_reference` and the split-policy report text calls it "the frozen research split" (wording only). | behaviour (split stays the research split by default) |
| `bdsl/full/features.py` | Extraction settings from `config/extraction.yaml` (same model hash, thresholds, 15 fps, VIDEO mode). **Parallel** MediaPipe worker processes with progress and time estimate. Extraction diagnostics and a **hand-absence analysis** (wrist outside the picture vs. likely detection miss, from MediaPipe pose image coordinates and visibility) are kept in each feature file's metadata. QC report adds coverage quantiles and hand-absence totals. Empty split tables keep their columns. The 208-value representation, masks, interpolation (max 5 frames) and normalization are unchanged. | engineering (new feature version, same method) |
| `bdsl/full/extract_worker.py` | Passes the running mode from the request. | engineering |
| `bdsl/full/foundation.py` | Provenance snapshot covers the lab folder layout. Run identity split into **training code** (must match to load a trained model) and **evaluation code** (pinned at the study freeze); app/UI/tests/docs are outside both. Environment report adds OpenCV and matplotlib. | identity |
| `bdsl/full/training.py` | Run identity uses the scoped training-code digest and excludes `session_seconds`, `checkpoint_steps`, `validation_batch` (they never change a model). `resume=auto` starts a new run when the latest run failed or has a different identity (old runs are kept); `resume=new` added. **Batched validation inference** (exact up to rounding). Per-epoch progress lines. CUDA out-of-memory marks the run *interrupted* with advice. Session limit 0 = none. Run IDs start with `labpc_`. One registry per workspace. | identity / engineering |
| `bdsl/full/dataset.py` | The in-memory feature cache holds every train/validation clip (4,096 instead of 64), so epochs stop re-reading and re-hashing files. | engineering |
| `bdsl/full/motion_models.py` | `Progressive.infer_batch`: several sentences decoded in lockstep, each stopping on its own counter (causal masking keeps rows independent). | engineering |
| `bdsl/full/protocol.py` | Final-attempt ledger in `<workspace>/final_attempts/`; freeze pins both training and evaluation code; an engineering subset can never consume the test set. | engineering |
| `bdsl/full/reference.py` | Exact normalized-sentence matching only (no LaBSE, which was never installed). Train+validation pool before the final test; all splits only after it. | behaviour |
| `bdsl/full/registry.py` | 2026-12-15: `upsert_seed_run` holds an inter-process file lock (`registry.csv.lock`, `fcntl` on Linux) around its read-modify-write, so two training jobs on two GPUs (different models) cannot lose each other's rows. Row contents and status rules are unchanged. Not part of the training-code identity. | engineering |
| `bdsl/full/__main__.py` | Lean low-level CLI for the remaining steps; Kaggle/packaging/rendering commands removed; `--lab-config`; `freeze-data` step. | engineering |

Everything else in `bdsl_avatar_lab/src/bdsl` is byte-identical to the main project.
