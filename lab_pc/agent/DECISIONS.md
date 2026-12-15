# Decisions (Lab PC)

Format: ID, date, decision, who decided, why. Owner = project owner. Agent = implementation choice
inside the owner's instructions (changeable; listed so it is visible).

- **LPD-01** (2026-12-14, owner) Lab PC = Ubuntu + RTX 3090 + Core i9; folder `lab_pc/` moved by USB;
  raw videos already on the Lab PC; Python's built-in web server; English UI, Bangla input via the
  Ubuntu keyboard; no Gradio/FastAPI, no cloud, no export requirement; exact dataset-reference
  matching only; localhost; human evaluation optional and never blocking; no Git steps in Lab PC docs.
- **LPD-02** (2026-12-14, agent) `lab_pc/src/bdsl` is a documented copy of the main project's research
  modules (portability: only this folder goes to the Lab PC). Differences: docs/CHANGES_FROM_MAIN.md,
  enforced by a test. The main project's code was not changed.
- **LPD-03** (2026-12-14, agent, research-preserving) Keep MediaPipe Holistic (same model file, thresholds,
  15 fps VIDEO mode) and the 208-value representation. Evidence: 12-video spot check, about 85% of
  missing-hand frames had the wrist outside the picture. A hand-absence analysis was added to the QC.
- **LPD-04** (2026-12-14, agent, research-preserving) Split policy default `frozen_reference`: keep the
  frozen research split; report new leakage evidence instead of moving videos. Re-extract features on
  the Lab PC (new feature version, same method) as the owner asked; compare with the frozen research features.
- **LPD-05** (2026-12-14, agent) RTX 3090 memory knobs: physical batch 8, frame budget 7200, validation
  batch 16; effective batch stays 8 (study). Mixed precision off. Feature cache in RAM.
- **LPD-06** (2026-12-14, agent) Run identity = training-code digest + result-defining config + data
  hashes; app/UI/tests/docs outside it; evaluation code pinned at the freeze. `session_seconds`,
  `checkpoint_steps`, `validation_batch` excluded from the identity.
- **LPD-07** (2026-12-14, agent, follows ADR-0014 limits) Unknown input words are listed and not
  translated; no neutral-pose segment (the motion models have no per-word timing). Input with no
  known word is refused. No warning for single words (owner).
- **LPD-08** (2026-12-14, agent) Before training the app offers a procedural DEMO motion (hands marked
  absent) and exact-match dataset references (MediaPipe landmarks of the real video + the video).
  Test-split references stay hidden until the final evaluation.
- **LPD-09** (2026-12-14, agent) No consolidated single-file app: the app needs the modular package and
  the web files anyway, and a second copy would have to be kept in sync for no benefit.
- **LPD-11** (2026-12-15, agent) GPU choice: one NVIDIA card per process, chosen before PyTorch starts
  (`hardware.gpu: auto` = least memory in use; `--gpu N`), with `CUDA_DEVICE_ORDER=PCI_BUS_ID` so
  numbers match nvidia-smi. No multi-GPU training of one model (it would change how batches are
  formed). Why: the Lab PC has two RTX 3090; GPU 0 drives the desktop; checkpoints must resume on either card.
- **LPD-12** (2026-12-15, agent) Optional two training jobs at once on different models (per-model
  locks, registry file lock). Recommended split: Progressive alone on one card, the rest on the other.
  Same runs as one job; only wall-clock time changes. The owner chooses whether to use it.
- **LPD-13** (2026-12-15, agent recommendation, owner may change) Storage: code, `.venv` and the live
  workspace on `/` (`~/lab_pc`, ext4, about 20-30 GB of 115 GB free); raw videos stay where they are
  (read-only); the 2.7 TB `/media/dhrubo/df` drive for backups. Live workspace moves to the big drive
  only if `/` runs low and the drive is ext4 and permanently mounted.
- **LPD-10** (2026-12-14, agent) The Lab PC workspace has its own final-attempt ledger
  (`workspace/final_attempts/`); the Lab PC is the authority for the single test attempt.
