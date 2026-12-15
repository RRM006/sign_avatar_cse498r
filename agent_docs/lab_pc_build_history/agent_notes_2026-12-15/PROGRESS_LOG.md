# Progress log (newest first)

Add one dated entry per session: what was run, what happened (with numbers), what changed.

## 2026-12-15 — adapted to the real Lab PC facts (build PC; no Lab PC run yet)

- Owner reported the Lab PC (see HARDWARE_AND_ENVIRONMENT.md): Ubuntu 24.04.5, 2× RTX 3090,
  driver 580.196.07, i9-14900K, 62 GiB, `/` 115 GB free, 2.7 TB drive at /media/dhrubo/df, no uv, no nvcc.
- Code changes (all outside the training-code identity; research method unchanged):
  `src/labpc/gpu.py` (new; one card per process, `CUDA_DEVICE_ORDER=PCI_BUS_ID`), `--gpu` on
  check/train/evaluate/serve/verify, `hardware.gpu` setting (`src/bdsl/settings.py`, documented),
  per-model training locks (`src/labpc/common.py`, `train.py`, `status.py`), inter-process lock in
  `src/bdsl/full/registry.py` (documented), environment check lists all GPUs and checks workspace
  storage (`checks.py`), browser opened only with a desktop display (`server.py`), separate process
  file per background job (`scripts/lib.sh`), `libportaudio2` (`scripts/install_system_deps.sh`),
  GPU numbers and storage in `scripts/check_system.sh`, comments in `config/lab_pc.yaml`.
- New tests `tests/test_lab_pc_hardware.py` (20). Full suite: 132 passed, 0 skipped (Windows, CPU).
  Without the registry lock, 3 concurrent writers kept only 32 of 75 rows; with it, 75 of 75.
- Real-data subset again: `prepare --subset 40 --workers 4` PASS in 1.8 min of MediaPipe; frame counts
  and coverage equal to the Windows research features. Quick 3-epoch models trained (CPU; never results).
- Browser check of the app: empty workspace (DEMO ONLY), subset models (ENGINEERING TEST MODELS):
  demo, three model panels, dataset reference avatar and video, word table, English input refused.
- Docs: new `docs/LAB_PC_EXECUTION_GUIDE.md`; updated README, UBUNTU_GUIDE, CONFIGURATION,
  TROUBLESHOOTING, TRAINING_AND_EVALUATION, CHANGES_FROM_MAIN. `COPY_CHECK.sha256` regenerated.

## 2026-12-14 — folder built on the Windows desktop (no Lab PC work yet)

- Built `lab_pc/`: research pipeline copy (documented changes), Lab PC tools, launchers, app, tests, docs.
- Setup progress: none on the Lab PC.
- Preparation: engineering subset of 30 real videos only (Windows, CPU): PASS; MediaPipe 1.2 min with
  4 processes; features identical to the frozen Windows set (frame counts and coverage).
- Training: engineering check on CPU PASS (Progressive is slowest: 310 s for 6 steps on CPU, because
  an untrained model decodes up to 900 frames per validation clip); quick 3-epoch subset models only.
- Tests: 112 passed. End-to-end: 17/17 PASS. Browser: verified.
- The build PC's `workspace/` was deleted before handing over; key reports kept in docs/verification_evidence/.
