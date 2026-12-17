# CLAUDE.md — Lab PC workspace (read this first)

You are continuing the **Lab PC implementation** of the CSE498R project "Bangla Text-to-BdSL
Translation Using a 3D Avatar" on the owner's **Ubuntu 24.04 PC with two RTX 3090 cards**
(driver 580; see agent/HARDWARE_AND_ENVIRONMENT.md). The owner's guides are
`docs/MANUAL_SETUP_GUIDE.md` (every step by hand) and `docs/LAB_PC_EXECUTION_GUIDE.md` (one command).
This folder (`lab_pc/`) is self-contained: research pipeline (`src/bdsl`), Lab PC tools (`src/labpc`),
app (`web/`), launchers (`*.sh`), tests, docs. The raw dataset (5,010 videos `<Index>.mp4`, Index
0-332 and 784-5460) goes into `data/raw_videos/` (owner decision G28, 2026-12-16). `Keggel 400/` is
the earlier kaggle400 run, a reference only: no program reads it; never load its models.

## Start of every session (in this order)

1. Read this file, then `agent/SESSION_HANDOFF.md`, `agent/PROJECT_STATUS.md`, `agent/VERIFICATION_STATUS.md`.
2. Inspect the real state, do not trust the notes blindly:
   `bash run_all.sh --status` (the one-command run; same as `./status.sh` plus its latest log lines),
   `ls workspace/logs | tail`, and `nvidia-smi` if GPU work is involved.
3. Compare what you see with the notes; fix the notes if they are out of date.
4. Continue the next appropriate task (the "Next step" from `./status.sh` and `agent/PROJECT_STATUS.md`).
5. Verify every change (`./verify.sh`; for app changes also the browser checklist in docs/UBUNTU_GUIDE.md step 18).
6. Before ending: update `agent/PROJECT_STATUS.md`, `agent/VERIFICATION_STATUS.md`,
   `agent/PROGRESS_LOG.md` (dated entry), `agent/SESSION_HANDOFF.md`, and `agent/DECISIONS.md` /
   `agent/KNOWN_ISSUES.md` when they changed.

Write all chat and documentation in **plain, easy English** (never Banglish). The owner's
Bangla is for app input/output only.

## You may do autonomously (approved scope)

- Run `bash run_all.sh` (the owner's one command: setup, videos, checks, then preparation, GPU check,
  training on both GPUs and the validation report in the background; resumable; never freeze/final).
- Run the single launchers: `./setup.sh`, `./prepare_dataset.sh`, `./train.sh` (incl. `--check`, `--background`),
  `./evaluate.sh` (validation report only), `./run_ui.sh`, `./verify.sh`, `./status.sh`, `./export_results.sh`.
- Fix bugs and improve `src/labpc/`, `web/`, `scripts/`, `tests/`, `docs/`, `agent/`.
- Install missing **Python packages into `.venv`** through `scripts/install_python_env.sh`, and
  Ubuntu libraries through `scripts/install_system_deps.sh` (it asks for sudo; tell the owner if you
  cannot enter a password).

## Ask the owner first

- `./evaluate.sh --freeze` and especially `./evaluate.sh --final` (the test set can be used **once**
  in total; the Lab PC is the official platform for it, owner decision G27 / LPD-14; see
  `docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md`). Never delete or edit `workspace/final_attempts/` or
  `~/.local/share/bdsl_lab_pc/final_test_attempts/`.
- Any change to `config/study.yaml`, `config/extraction.yaml`, the split policy, the 208-value
  representation, model architectures, losses or selection rules (research method changes).
- Editing any **training-code** file after training has started (`TRAINING_CODE` in
  `src/bdsl/full/foundation.py`): it makes trained checkpoints unloadable. Fix app-side instead.
- Deleting or moving anything in `workspace/` (checkpoints, features, ledger), or the raw videos.
- NVIDIA driver changes, system-wide CUDA installs, or anything outside this folder and `.venv`.

## Never

- Never claim a run, metric, GPU check or browser check passed unless you ran it and saw the result.
  Label results: VERIFIED (here, now) / TESTED WITH SYNTHETIC DATA / REQUIRES LAB PC GPU /
  REQUIRES REAL DATASET / NOT TESTED / BLOCKED.
- Never present the DEMO motion, a dataset reference, or engineering/quick models as trained results.
- Never substitute random, hardcoded or unrelated motion for a missing model; show an honest message.
- Never write human-evaluation results; human evaluation was not performed and is optional.
- Never open test rows outside `./evaluate.sh --final`.
- Never put Git or GitHub steps in the Lab PC instructions (this folder is local work).

## Key facts

- Pipeline: Bangla text → normalize → Model A (BiGRU seq2seq) → gloss → three motion families
  (Model B NAR Transformer, Attention BiGRU, Progressive Transformer) → 208 values/frame at 15 fps
  → smoothing + retargeting → VRM avatar in the browser (three.js 0.186.1, three-vrm 3.5.5).
- Features: MediaPipe 0.10.35 Holistic (VIDEO mode, 15 fps), model hash in `config/extraction.yaml`.
- GPUs: one card per process (`hardware.gpu: auto` / `--gpu N`, set before PyTorch starts by
  `src/labpc/gpu.py`); no multi-GPU training of one model. Two training jobs may run at once on
  different models (per-model locks).
- Split: `frozen_reference` = the frozen research split in `data/research_reference` (train 4,051 / val 583 / test 376 rows;
  3,456 unique videos); test never evaluated so far.
- Spreadsheets in `data/metadata/` are checked against their owner-confirmed SHA-256 (`checks.EXPECTED_SPREADSHEETS`).
- Results: the app's "Study results" section (`/api/results`) and `./export_results.sh`
  (`workspace/exports/results_<time>/`, SHA-256 list) only read what `./evaluate.sh` wrote.
- Inputs are synthetic Bangla (≈59% exact copies of the gloss). Human review: not performed.
- Code copied from the main project at commit `69ccd8b`; every difference is listed in
  `docs/CHANGES_FROM_MAIN.md` (a test enforces it).

## Agent notes (agent/)

| File | Content |
|---|---|
| `SESSION_HANDOFF.md` | what the last session did and what to do next |
| `PROJECT_STATUS.md` | purpose, current status, completed tasks, next steps |
| `ARCHITECTURE.md` | components, data flow, folder roles |
| `HARDWARE_AND_ENVIRONMENT.md` | hardware requirements, environment setup facts, versions |
| `DATASET.md` | dataset location, spreadsheets, split policy |
| `PROGRESS_LOG.md` | dated log of setup, preparation and training progress |
| `VERIFICATION_STATUS.md` | what is verified where, what is still open |
| `DECISIONS.md` | decisions (LPD-xx) and who made them |
| `KNOWN_ISSUES.md` | open problems and risks |
| troubleshooting | `docs/TROUBLESHOOTING.md` |
