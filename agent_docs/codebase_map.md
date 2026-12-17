# codebase_map.md - Where Everything Lives

## 2026-12-17 (later) - Lab PC folder names (ADR-0055)

- `bdsl_avatar_lab/` = the Lab PC folder (formerly `lab_pc/`; every `lab_pc/...` path below means
  `bdsl_avatar_lab/...` now). Start page `bdsl_avatar_lab/README.md`; detail
  `bdsl_avatar_lab/docs/MANUAL_SETUP_GUIDE.md`.
- `bdsl_avatar_lab/kaggle400_run1_reference/` (formerly `Keggel 400`, with a README): old Kaggle run,
  reference only, git-ignored.
- `bdsl_avatar_lab/old_unused_files/` (formerly `junk_lab_pc/`): old files, safe to delete, git-ignored
  (also the long docs set aside on 2026-12-17).
- `bdsl_avatar_lab/docs/`: 5 guides (MANUAL_SETUP_GUIDE, TROUBLESHOOTING, APP_GUIDE, HOW_IT_WORKS,
  OFFICIAL_RESULTS_AND_FINAL_TEST). Developer records of the copied research code:
  `bdsl_avatar_lab/src/bdsl/CHANGES_FROM_MAIN.md` and `COPIED_FROM_MAIN.json` (checked by `tests/test_portable.py`).

## 2026-12-17 - Lab PC inputs from raw videos + FinalSheet2 only (ADR-0054)

- `lab_pc/src/labpc/sentences.py` + `sentence_rewrites.json`: Model A input sentence per meaning
  (rules, 348 hand-written fixes, uniqueness, `EXPECTED_FINGERPRINT`).
- `lab_pc/src/labpc/inputs.py`: preparation step "inputs" -> `workspace/inputs/pairs.xlsx`,
  `draft.csv`, `INPUTS.json`; points the research modules at them.
- `lab_pc/config/prior_exposure.yaml`: the 485 videos earlier experiments used (never in test).
- `lab_pc/tests/test_inputs.py`: tests for the above (incl. the real FinalSheet2 and a fresh split).
- `lab_pc/junk_lab_pc/`: files no program needs (Keggel 400, `UBUNTU_GUIDE.md`,
  `LAB_PC_EXECUTION_GUIDE.md`, `KAGGLE_400_REFERENCE.md`, lab_pc `CLAUDE.md` and `agent/`, the November
  paired workbook, draft split, review sample and `research_reference/`); git-ignored; to be deleted
  before handing lab_pc on. Entries below that name these files are historical.
- `lab_pc/data/metadata/` now holds only `FinalSheet2.xlsx` + README. Main guide:
  `lab_pc/docs/MANUAL_SETUP_GUIDE.md` (Appendix A one-command route, E browser check, F checklist).
- `agent_docs/lab_pc_build_history/agent_notes_2026-12-16/`: the last lab_pc AI notes.

## 2026-12-15 (later) - one-command run

- `lab_pc/run_all.sh` (the owner's one command) and `lab_pc/src/labpc/pipeline.py` (video search,
  worker/GPU plan, resumable step runner, `RUN_ALL.json` / `RUN_ALL_SUMMARY.md`).
- `lab_pc/data/research_reference/` (renamed from `reference_windows`).
- `agent_docs/lab_pc_build_history/`: build-PC notes and evidence kept outside lab_pc.

## 2026-12-15 - Lab PC additions

- `lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md`: the owner's main guide for the real Lab PC (15 parts).
- `lab_pc/src/labpc/gpu.py`: chooses one NVIDIA card per command before PyTorch starts
  (`hardware.gpu` in `lab_pc/config/lab_pc.yaml`, `--gpu N`).
- `lab_pc/tests/test_lab_pc_hardware.py`: tests for GPU choice, locks, registry, storage, browser guard.

## 2026-12-14 - Lab PC folder

- `lab_pc/`: self-contained Lab PC system (Ubuntu, RTX 3090); untracked in Git. Entry points
  `lab_pc/README.md`, `lab_pc/CLAUDE.md`, `lab_pc/docs/UBUNTU_GUIDE.md`.
- Launchers in `lab_pc/`: `setup.sh`, `prepare_dataset.sh`, `train.sh`, `evaluate.sh`, `run_ui.sh`,
  `verify.sh`, `status.sh`; helpers in `lab_pc/scripts/`. Settings in `lab_pc/config/`
  (`lab_pc.yaml` machine, `study.yaml` research, `extraction.yaml` MediaPipe).
- Preparation code: `lab_pc/src/labpc/prepare.py` (step order); `lab_pc/src/bdsl/full/data.py`
  (pairs, manifest, split); `lab_pc/src/bdsl/full/features.py` (parallel MediaPipe, QC, freeze,
  preprocessing); `lab_pc/src/bdsl/features/extract.py` and `normalize.py` (208 values per frame).
- Training code: `lab_pc/src/labpc/train.py` (launcher); `lab_pc/src/bdsl/full/training.py`
  (training loop, checkpoints, resume), `motion_models.py`, `dataset.py`;
  `lab_pc/src/bdsl/models/text2gloss.py` (Model A) and `gloss2motion.py` (Model B).
- App: `lab_pc/src/labpc/server.py` and `lab_pc/web/`. Tests: `lab_pc/tests/`.
- `lab_pc/src/bdsl` is a copy of the research code; differences in `lab_pc/docs/CHANGES_FROM_MAIN.md`.
- `lab_pc/COPY_CHECK.sha256`: file list for checking the USB copy; regenerate it after any change
  (it excludes the optional `lab_pc/Keggel 400/` reference folder).
- 2026-12-16: `lab_pc/docs/MANUAL_SETUP_GUIDE.md` (the owner's step-by-step manual, G29),
  `lab_pc/docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md` (G27), `lab_pc/docs/KAGGLE_400_REFERENCE.md`,
  `lab_pc/data/metadata/README.md`, `lab_pc/data/raw_videos/README.md` (the video place, G28);
  `lab_pc/export_results.sh` + `lab_pc/src/labpc/export.py` (results and evidence export);
  `lab_pc/src/labpc/results.py` (the app's Study results, `/api/results`);
  `lab_pc/src/labpc/final_ledger.py` (home-folder record of the one final test);
  `lab_pc/tests/test_results_export.py`.
- `lab_pc/Keggel 400/`: the kaggle400 run 1 notebooks and part of its outputs (reference only,
  git-ignored in `lab_pc/.gitignore`; no program reads it).
- Notes: `lab_pc/agent/` (phase tracker `LAB_PC_EXECUTION.md`). Data, models and outputs inside
  `lab_pc/` are ignored by `lab_pc/.gitignore`.

## 2026-11-30 - Paused Kaggle repair/V2 restart map

Both kits are prepared but NOT_RUN on Kaggle, confirmed by the owner at session close.
Existing locations inspected in this session; no kit/source/package file added, moved or changed.

- `KAGGLE_TRANSPORT_REPAIR_20261129/`: extracted repair kit at the project root, with README,
  source recovery text, repair manifest and notebooks. ZIP also under `work/export/full_v1/`.
- `work/export/full_v1/KAGGLE_READY_V2_20261129.zip`: existing V2 delivery archive.
- `work/export/full_v1/KAGGLE_READY_V2_20261129/`: extracted V2, retaining exact-byte source
  recovery and adding runtime dependency setup across ten wrappers. Contains `README.md`,
  `PROJECT_EXPLANATION.md`, `runtime_setup.py`, `runtime_tests.json`, `VERIFICATION.json`,
  `RUN_LOCAL_DEMO.ps1`, source recovery text and delivery manifest.
- V2 `notebooks/00_preflight.ipynb`: suggested restart if the owner resumes Kaggle; later
  notebooks 01-09 cover training, validation, freeze, final, render export and return transport.
- `agent_docs/current_task.md`: authoritative 2026-11-30 pause and next-session instruction;
  previous launch/monitor instructions are retained as historical snapshots.

## 2026-11-29 - Kaggle transport recovery wrappers

- versions/full_v1/notebooks_transport_recovery/: ten additional importable notebook wrappers;
  original immutable notebook/package files retained.
- work/export/full_v1/KAGGLE_TRANSPORT_REPAIR_20261129/: SOURCE_SNAPSHOT_BASE64.txt (encoded
  original pinned code only), repaired notebooks, README and hash manifest; ZIP beside the folder.
- work/full_v1/transport_recovery/: stdlib recovery function, builder, fourteen fixture results and
  saved delivery identity. Test fixtures under work/junk/transport_repair_tests_20261129.

## 2026-11-29 - Work cleanup and retained runtime inputs

- work/README.md: current purpose of kept work folders and exact ready Kaggle upload ZIP.
- work/junk/20261129T210831882/: generated/superseded copies moved reversibly, no deletions.
- work/cleanup_records/20261129T210831882/: MOVE_RESULTS.csv, per-file MOVE_MANIFEST.csv,
  skipped paths, protected hashes, RESULT.json and optional RESTORE.ps1.
- tools/quarantine_work_junk.ps1: explicit -Apply cleanup with path/reparse checks, no deletes;
  default dry run. Current package, paired sources, reports and registry stay at original paths.
- Report QA PNGs and copied test fixture trees moved; source/templates/check JSONs remain.

## 2026-11-29 morning - Overnight recovery helpers

- tools/audit_full_v1_features.ps1: read-only installed-Node ZIP/NPY schema/finite/provenance audit.
- tools/test_full_feature_audit.ps1: valid/corrupt derived-fixture tests; original features protected.
- tools/run_full_v1.ps1: ResumeAndPackage, timing preservation, live phase status, scoped KeepAwake.
- tools/start_full_v1_background.ps1: independent hidden owner PowerShell launch + PID/log receipt.
- tools/status_full_v1.ps1: read-only file counts and latest phase/final-report status.
- agent_docs/OVERNIGHT_RECOVERY_2026-11-29.md: actual audit/reboot evidence and one-command handoff.
- work/full_v1/recovery/: ignored audit reports/fixtures/background logs; no dataset source copies.

## 2026-11-29 - Full-scope completion and manifest recovery

- src/bdsl/io.py: bounded retry for Windows replacement denials; permanent errors remain failures.
- src/bdsl/full/data.py: batched manifest cache persistence/resume; six new recovery tests across
  tests/test_io.py and tests/test_full_study.py (NOT_RUN after patch).
- tools/run_full_v1.ps1: PrepareAndPackage runs current verification and all local data/package steps.
- versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md: full upload/training/resume/results/avatar guide.
- agent_docs/P00_P16_REMAINING_WORK_STATUS.md: actual evidence and pending work for every part.

## 2026-11-28 - New full-study implementation (runtime unverified)

- src/bdsl/full/: original-Names adapter, connected splits, fresh-process full extraction, strict
  derived targets, train-only preprocessing/dataset, three motion families, shared resumable trainer,
  metrics/comparison/once-only protocol, local LaBSE references, VRM preparation/localhost recorder,
  optional Gradio UI, feature-only packaging and result verification. CLI: python -m bdsl.full.
- configs/full_v1/study.yaml: explicit approved starting settings, labelled estimates.
- versions/full_v1/notebooks/: ten generated operational notebooks, no stored outputs; final notebook disabled.
- versions/full_v1/README_KAGGLE.md: owner PC -> private Kaggle -> resume -> verified results -> PC avatar.
- web/avatar_viewer/comparison.html and comparison_viewer.js: shared Panel retargeter, labelled
  real/model panels, native durations, one-pass local WebM save. Legacy viewer still enters its old main.
- tools/run_full_v1.ps1: Verify / Prepare / Package, no implicit install/cloud/Git/final scoring.
- tools/build_full_notebooks.ps1 and verify_full_notebooks.py: reproducible notebook generation/checks.
- tools/export_full_code_bundle.ps1: hash-verified code/notebook handoff (not the feature dataset).
- tests/test_full_study.py: synthetic engineering checks; current Python execution NOT_RUN.
- agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md: exact part acceptance and technical runtime gap.

## 2026-11-28 - Active workflow and tracking additions

- tools/p01_native.ps1: captures native stderr text with actual exit-code status for verification.
- tools/test_p01_native.ps1: five actual PS/native regressions, including real whitespace failure.
- work/full_v1/foundation/completion_20261128/: cumulative P01 PASS record and current source ZIP/
  receipt (100 payloads); original failed owner report remains unchanged in its dated run folder.
- agent_docs/inspection_logs/2026-11-28_p01_git_warning_fix.md: commands/component evidence for
  owner 266-pass suite, wrapper correction, native checks and cumulative P01 acceptance.

- agent_docs/inspection_logs/2026-11-28_p01_b1_logging_fix.md: actual owner 265-pass/one-fail log,
  empty-B1 summary/logger correction, attempted focused verification and protected-hash checks.
- work/full_v1/foundation/p01_b1_logging_fix_2026-11-28.json: ignored patch fingerprint/owner-run
  receipt; post-fix runtime verification pending. Previous source/review archives stay frozen.

- .gitattributes: LF text/binary policy; no historical renormalisation performed.
- src/bdsl/full/: P01 foundation CLI, source snapshot/content-byte hashes, environment report,
  final-state/output manifest ordering and compatible per-seed registry. Owner Python checks PASS.
- src/bdsl/retrieval.py: shared no-related-candidate filter; train/eval report unavailable coverage.
- tests/test_full_foundations.py: P01 regressions included in the owner's 266-pass suite.
- tools/verify_p01.ps1: owner-PC offline/no-install verification and private real logs/report.
- tools/snapshot_p01_review.ps1: PowerShell/.NET fallback source review ZIP/hash receipt; executed.
- agent_docs/P01_IMPLEMENTATION_REPORT.md: actual changes, failures, boundaries and owner command.
- agent_docs/inspection_logs/2026-11-28_p01_commands.md: exact commands and observed outcomes.
- work/full_v1/foundation/: ignored verification failure, static checks, source ZIP and receipt.
- work/export/BDSL_P01_DELIVERY_2026-11-28_v2.zip: corrected consolidated source/plan/paired-data/review
  bundle; actual payload hashes verified. It is not an implemented Kaggle training package.

- agent_docs/KAGGLE_OWNER_WALKTHROUGH.md: beginner operation/delivery explanation before plan
  approval. Lists proposed notebook roles, durable output transfer/resume and local demo workflow;
  does not provide or claim existing full-dataset training notebooks.
- agent_docs/inspection_logs/2026-11-28_kaggle_walkthrough_commands.md: inspection commands,
  actual missing-tool/path findings and walkthrough documentation checks.

- research/design_proposals/06_full_dataset_kaggle_execution_plan.md: complete consolidated review
  draft with eighteen part contracts and exact command-status/test/recovery/Kaggle/evaluation gates.
  Its proposed CLI interfaces/notebooks are not implemented by this document.
- work/export/BDSL_PLANNING_REVIEW_2026-11-28.zip and matching receipt/staging directory:
  local ignored review bundle of proposal 06 and existing paired data/review/split artifacts;
  hash verified, not a completed full-data Kaggle training package.

- agent_docs/inspection_logs/2026-11-28_phase2_followups_commands.md: continued Phase 2
  decision/tracking reads: ADR-0041 full sequences, ADR-0042 reviewer availability and ADR-0043
  owner-only package choice/optional-input-ablation discussion.

- agent_docs/inspection_logs/2026-11-28_avatar_length_commands.md: ADR-0040 rendering-choice
  tracking and saved-duration/config audit for the still-pending sequence-length discussion.

- agent_docs/inspection_logs/2026-11-28_model_selection_rendering_commands.md: ADR-0039 family
  selection tracking, actual viewer/export source inspection and rendering-scope discussion.

- agent_docs/inspection_logs/2026-11-28_quota_model_recommendation_commands.md: current quota
  record, actual source/saved-run inspection and primary-source model discussion; no new experiment.

- agent_docs/inspection_logs/2026-11-28_deadline_window_commands.md: documentation-only readback
  for ADR-0037 one-week window; current Kaggle compute is the next Phase 2 topic.

- agent_docs/inspection_logs/2026-11-28_model_count_scope_commands.md: decision/tracking-only
  readback for ADR-0036; no data or model experiment.

- agent_docs/PHASE2_DISCUSSION_PLAN.md: confirmed synthetic-pairing route, measured counts,
  draft split, reporting limits and remaining Phase 2 topics; not proposal 06.
- work/paired_dataset/ (ignored): FinalSheet2_paired.xlsx/CSV, paired_split.csv, review CSVs,
  metadata/verification, build_paired.mjs, conservative_catalog.mjs, individual_rewrites.json
  and verify_saved_files.ps1. Local derived data; never public Git content. No trainer integration yet.
- agent_docs/inspection_logs/2026-11-28_paired_dataset_commands.md: exact executed commands/results.

- agent_docs/inspection_logs/2026-11-28_phase2_topic1_commands.md: Phase 2 first-topic orientation
  commands and documentation verification; active question is in current_task/open_questions.

- agent_docs/PHASE1_FIX_FIRST_2026-11-28.md: Phase 1 evidence/impact/proposed-fix/effort assessment;
  not proposal 06 and not approved implementation.
- agent_docs/inspection_logs/2026-11-28_phase1_commands.md: exact Phase 1 inspection/verification scripts.

- PROGRESS.md: dated done/in-progress/next/blocked status and Phase 0 inspection findings.
- agent_docs/full_dataset_workflow_requirements.md: accepted owner requirements, phase order,
  language/source/blocker amendments and future package requirements; not a plan.
- agent_docs/inspection_logs/2026-11-28_phase0_commands.md: exact read-only inspection scripts/results.
- work/registry.csv: new header-only global experiment registry, ignored by existing work/ rule.
  This tracking folder does not restore legacy execution/output roots. Version-local registries remain.
- ADR-0032 to ADR-0044 are current. Proposal 06 is a review draft; no new model implementation.

**Last updated:** 2026-10-23 (Session 9: run-1 results in `kaggle/outputs/` + `kaggle/processed/qc/`, notebook-07 safety stop, new `.gitignore` rules, committed as `b705768`; Session 8: `kaggle/` folder + kaggle400 code; Step B: copies, lock, commit `933e903`, upload zip)

It holds research material, data, project docs, annotations and the code so far (2026-10-22): configuration, environment check, dataset manifest, leakage groups, split S1, pilot selection, MediaPipe feature extraction + QC, and gloss drafting + validation.

---

## Current structure (real, verified 2026-10-22)

```
sign_avatar_cse498r/
├── CLAUDE.md                        # Short root guide; AI reads it first every session
├── README.md                        # Project summary: confirmed scope, confirmed decisions, open items
├── pyproject.toml                   # Package `bdsl`; pinned deps (extras: extract, train; group: dev)
├── uv.lock                          # Exact resolved versions (96 packages); `uv sync` rebuilds .venv
├── configs/                         # Layered YAML: base.yaml ← env/{local,kaggle,colab}.yaml ← data/{pilot50,full,kaggle400}.yaml
├── src/bdsl/                        # config.py (layers, ${…} refs, hash, --set parsing) · paths.py (project root) · io.py (atomic writes, SHA-256, line-ending-independent hash) · env.py (environment checks) · device.py (CUDA/CPU choice, RNG states; Session 8) · provenance.py (clean-code rule, env.json, registry; Session 8) · cli.py (manifest / split / pilot-select / pilot-copy / extract / gloss-draft / gloss-validate [--allow-test-data] / train-text2gloss / train-gloss2motion [--data kaggle400, --max-steps, --set, --device, --not-for-paper] / list-runs / freeze / evaluate / demo)
│   ├── text/                        # normalize.py (norm_v1) · tags.py (indicative word lists) · gloss_rules.py (G0 v0.1) · annotations.py (schema, validator incl. test-data rule, overwrite guard)
│   ├── models/                      # text2gloss.py (A-GRU, vocab, greedy/beam) · train_text2gloss.py (Day 3 run, TEST labels) · gloss2motion.py (Model B NAR Transformer, masked loss) · train_gloss2motion.py (Day 4 run, B0/B1, predictions) · baselines.py (G0, B0 mean motion, B1 retrieval)
│   ├── avatar/                      # postprocess.py (One-Euro, hand rest blend) · retarget.py (rt-v1 bone solver, round trip) · export.py (motion JSON, skeleton MP4) · demo.py (sentence → Model B + B1 demo)
│   ├── eval/                        # text_metrics.py (gloss WER, exact match, tag accuracy, BLEU-4/chrF via sacreBLEU) · motion_metrics.py (MPJPE, DTW-MJE, duration, velocity/jerk, hand energy, diversity) · bootstrap.py (95% CIs) · kaggle400_eval.py (freeze, val / final test evaluation, test lock, error analysis)
│   ├── data/                        # video.py (probe) · manifest.py · groups.py (leakage groups) · split.py (S1, leakage checks) · pilot.py (selection + copy) · kaggle400.py (kaggle400 layout, split lock, test-split guard)
│   └── features/                    # layout.py (npz contents, feat_ver, privacy check) · extract.py (MediaPipe, 15 fps grid) · qc.py (QC + mode comparison) · normalize.py (Model B frames: 208 values, masks, gap interpolation, standardiser)
├── tests/                           # pytest: config, paths, io, normalize, groups_split, pilot, features, gloss, text2gloss, gloss2motion, avatar (140 tests) + k400_split, k400_training, k400_misc, k400_helpers.py (Sessions 8–9; 210 tests pass in the AI workspace and on the desktop, 2026-10-23)
├── kaggle/                          # Session 8 (2026-10-23): the kaggle400 experiment, see kaggle/README.md
│   ├── README.md · GUIDE_KAGGLE_STEP_BY_STEP.md · requirements_kaggle.txt
│   ├── data/                        # GITIGNORED (videos). train|val|test/{videos/, <split>_manifest.csv}, subset_manifest.csv, SPLIT_REPORT.md, SPLIT_SUMMARY.png, SPLIT_LOCK.json, SELECTION_META.json, COPY_VERIFICATION.csv (the 10 small files are force-added by run_local_steps.ps1; committed in `933e903`; the 400 videos, 5.94 GB, are on the desktop only)
│   ├── processed/                   # features/<split>/ (GITIGNORED, made on Kaggle) · qc/ (run-1 extraction QC: qc.csv, failures.csv, hand_coverage_summary.csv, extract_run.json) · glosses/ (G0 pseudo-glosses + g0_corpus_v1.txt) · vocab/ (TRAIN only)
│   ├── notebooks/                   # 00_env_check_kaggle … 09_avatar_export (generated by tools/build_notebooks.py; stored without outputs; run on Kaggle 2026-10-23, results in outputs/; 07 stops before the freeze if sacrebleu is missing, Session 9)
│   ├── src/                         # k400_run.py (commands) · verify_split.py · k400/ (select, splitio, lock, verify, copyvid, package, setup, mp_env, extract, gloss, report, tables, figstyle, avatar)
│   ├── tools/                       # run_local_steps.ps1 (desktop steps) · build_notebooks.py · commit_message.txt
│   ├── outputs/                     # run 1 (2026-10-23): RUN1_NOTES.md (read first), runs/, eval/, predictions/, tables/ (T1–T8), figures/ (F1–F6), avatar/ (motion_modelB.json only), registry.csv, frozen_config.json, FINAL_TEST_LOCK.json, RESULTS_SUMMARY.md, OUTPUT_HASHES_run1.csv (.pt/.npz/.mp4 GITIGNORED; motion_real/B1 + env/mediapipe_route.json GITIGNORED, kept on the desktop; committed in `b705768`)
│   └── work/                        # GITIGNORED: upload/bdsl-k400-933e9032.zip (5.94 GB, from commit `933e903`, 2026-10-23) · run_local_steps_<time>.log (one per script run) · downloads/run1/k400/ (all 2,448 run-1 output files incl. checkpoints, features, videos) · commit_message_run1.txt
├── web/avatar_viewer/               # index.html + viewer.js: two VRM avatars side by side (three 0.186.1 + three-vrm 3.5.5 via jsDelivr), mirror toggle, .webm recording
├── .claude/launch.json              # local preview server for the viewer (http.server on 127.0.0.1:8765)
├── notebooks/
│   ├── 00_env_check.ipynb           # Writes work/reports/env_report.json; stored without outputs (run on Day 1)
│   ├── 01_manifest.ipynb            # = bdsl.cli manifest / split / pilot-select (pilot-copy behind the approval note)
│   ├── 02_extract.ipynb             # = bdsl.cli extract --data pilot50 --mode video + QC summary
│   ├── 03_gloss.ipynb               # = bdsl.cli gloss-draft / gloss-validate (01–03: no outputs, not yet executed)
│   ├── 04_train_text2gloss.ipynb    # = bdsl.cli train-text2gloss (no outputs, not executed)
│   ├── 05_train_gloss2motion.ipynb  # = bdsl.cli train-gloss2motion (no outputs, not executed)
│   └── 06_avatar_demo.ipynb         # = bdsl.cli demo (no outputs, not executed)
├── work/                            # GITIGNORED generated outputs: models/, reports/, manifests/ (manifest_v1), splits/ (S1_v0), pilot/ (selection), features/<feat_ver>/ (VIDEO fa89892d4908 = chosen, IMAGE 395e878f9861), features_resume_test/, runs/ (TEST_text2gloss_… Day 3 practice runs, ADR-0025; gloss2motion_… Day 4 runs + _superseded_day4_hand_offset/), demo/ (Day 5 demo folders + _superseded/), models/vrm/ (CC0 Base_Female.vrm + download/)
├── .venv/                           # GITIGNORED: Python 3.12.13 environment (uv)
├── annotations/                     # TRACKED (public): GLOSS_CONVENTION_v0.1.md (provisional) · REVIEW_GUIDE.md · REVIEWERS.csv (owner-maintained codes) · pilot50_v1_gloss_v01.csv (ADR-0015/0024)
├── agent_docs/                      # Living project docs (the "shared brain")
│   ├── session_protocol.md          # Start/end-of-session prompts
│   ├── current_task.md              # What we're doing now + the next step (overwritten each session)
│   ├── changelog.md                 # Session history, newest first
│   ├── milestone_log.md             # Milestones, phases, status
│   ├── constitution.md              # Stable purpose, rules, constraints, what's hard
│   ├── decisions.md                 # Owner-confirmed decisions (ADRs)
│   ├── open_questions.md            # Undecided questions + candidate options
│   ├── codebase_map.md              # This file
│   └── test_log.md                  # What was checked/tested + results
├── research/
│   ├── paper_reading_template.md    # The form used to analyse each paper
│   ├── papers/                      # 6 source PDFs — AI must NOT read these
│   │   └── README.md                # "Do not read" notice (ADR-0006) + PDF ↔ analysis index
│   ├── paper_analyses/              # Filled paper forms 01–06 + comparisons 07–08 (cleaned, ADR-0012)
│   ├── design_proposals/            # AI-written design PROPOSALS, not decisions
│   │   ├── 01_Beginners_Research_Guide_and_Initial_Project_Design.md   # older; partly superseded by 02
│   │   ├── 02_BdSL_Text-to-Sign_Research_and_Build_Guide.md            # newer
│   │   ├── 03_Stage1_Audit_and_Design_Plan_2026-10-21.md               # Session 2 plan; partly superseded by 04
│   │   ├── 04_Phase1_Design_Review_2026-10-22.md                       # Design review, approved in principle (ADR-0014–0021)
│   │   └── 05_FULL_DATASET_EXECUTION_PLAN.md                           # Session 6: full-dataset plan, PROPOSAL (not approved)
│   └── reports/                     # Session 6 (2026-10-22): PILOT_TEST_VERSION_COMPLETE_REPORT.{md,pdf} · FULL_DATASET_EXECUTION_PLAN.pdf (from proposal 05) · figures/ (7 SVG) · build_reports.py (system Python markdown-it-py + headless Chrome)
├── .gitignore                       # Ignores SIGN_LANGUAGE_DATA/, work/, dataset/pilot50_v1/videos/, .venv/, __pycache__/, .ipynb_checkpoints/; kaggle/data/, kaggle/processed/features/, kaggle/work/, checkpoints/.npz/.mp4/.zip under kaggle/outputs/, kaggle.json (Session 8); kaggle/outputs/env/mediapipe_route.json (Kaggle username, ADR-0029) and motion_real.json / motion_B1.json under kaggle/outputs/avatar/ (real people's landmarks, ADR-0017) (Session 9)
├── misc/pdf/                        # EMPTY, untracked folder on disk; left alone (ADR-0021)
└── dataset/
    ├── README.md                    # Dataset facts, status of each file, known/unknown
    ├── initial_dataset/
    │   ├── README.md                # Directory guide + AI rules for dataset work (2026-09-28)
    │   ├── DATASET_WORK_LOG.md      # Log of every dataset inspection/operation
    │   ├── FinalSheet2.xlsx         # CURRENT (ADR-0008). "Names" (Bangla sentence) + "Index"; 5,010 rows, Index 0–5460
    │   ├── FinalSheet_DuplicateGroups.xlsx  # 82 duplicate groups (178 rows); computed over FinalSheet.xlsx's 3,491 rows only
    │   ├── superseded/
    │   │   └── FinalSheet.xlsx      # Superseded (ADR-0008). 3,491 rows = first 3,491 rows of FinalSheet2.xlsx
    │   ├── SIGN_LANGUAGE_DATA/      # FULL SET: 5,010 <Index>.mp4 (66.3 GiB) + SESSION_LOG.md + copy of FinalSheet2.xlsx (identical). GITIGNORED — never add to git
    │   └── videos/                  # 50-clip sample (sample50), <Index>.mp4 (~767 MB), committed; byte-identical to SIGN_LANGUAGE_DATA copies
    └── pilot50_v1/                  # Pilot set (ADR-0017/0018/0022): README.md, SELECTION_PROTOCOL.md, pilot50_manifest.csv; videos/ = 50 copies (723 MB), GITIGNORED
```

`new_project_intake/` was retired (ADR-0021). `BOOTSTRAP_PROJECT_PROMPT.md` and `templates/` were
removed in commit `43598be` (recoverable from `15c9496`).

### Related material OUTSIDE this repo (read-only reference; found 2026-10-21)
- `D:\CSE498R\Sign_Language\CSE498R_v2\`: the earlier project (sign→voice recognition; git remote
  `RRM006/sign-language-to-voice`). It contains:
  - `src/`: `features.py`, `extract_landmarks.py`, `paths.py`, …
  - `tests/`, `analysis/`, `notebooks/` (never executed), `models/*.task` (holistic, hand, face, pose_lite);
  - `Sign_Language/{scripts,outputs,mediapipe_models,reports,SESSION_LOG.md}`: the July 2026 analysis
    scripts and their JSON/CSV outputs, including `duplicate_groups.csv`;
  - its own `agent_docs/`;
  - `Paper sign/` PDFs (not read).

  Different scope. Read-only reference: lessons only, no code copied (ADR-0021).
- `D:\CSE498R\Sign_Language.zip` (70 GB, not opened).

### Verified dataset facts
- Video filenames present: `0–3`, `328–332`, `784–794`, `3931–3950`, `5451–5460` (50 files). All 50 appear
  in `FinalSheet2.xlsx`.
- The 3 sheets and 50 videos are byte-identical to the originals in commit `15c9496` (git shows them
  as 100% renames).
- One signer per clip; distinct-signer count unverified (ADR-0008, `open_questions.md` B7).

### Paper ↔ analysis map
See `research/papers/README.md`.

---

## Planned structure (approved in principle, ADR-0014–0021)

Created step by step, only after the owner's go for each step. **Exists now (Days 1–5, 2026-10-22):** the configs base/env/data layers, src/bdsl/{config,paths,env,io,cli}.py, src/bdsl/{text,data,features,models,eval,avatar}/, web/avatar_viewer/, tests/, notebooks/00_env_check … 06_avatar_demo.ipynb, dataset/pilot50_v1/, annotations/, pyproject.toml + uv.lock. Everything else below is not created yet:
```
configs/ base.yaml · env/{local,kaggle,colab}.yaml · data/{pilot50,full}.yaml · model/*.yaml
src/bdsl/ config · paths · env · io · data/ · text/ · features/ · models/ · train/ · eval/ · avatar/ · cli
notebooks/ 00_env_check … 07_avatar_demo     tests/     web/avatar_viewer/
pyproject.toml + uv.lock
work/ (gitignored)     dataset/pilot50_v1/ (videos/ gitignored)
```
Details: research/design_proposals/04_… §F-13. New papers → research/papers/ + research/paper_analyses/09-…

---

## Important file rules
- **Don't read `research/papers/*.pdf`**. Use the analyses (ADR-0006).
- **Keep `videos/<Index>.mp4` aligned with the `Index` column** in the sheets. Don't rename videos.
- **Don't modify the dataset files.** The spelling is intentional (ADR-0008).
- **Don't add the full video set to git.** It sits in `SIGN_LANGUAGE_DATA/` on the desktop and is
  gitignored (ADR-0017). The 50-clip sample is already
  committed directly (no Git LFS).
- Several file and folder names contain spaces (e.g. analysis 05, most PDFs). Quote paths in shell
  commands.


---

## 2026-11-11 — Session 11 additions (append-only)

আগের map অপরিবর্তিত; নিচের paths নতুন/current additions। Runtime checks **not run**।

| Path | কাজ / অবস্থা |
|---|---|
| `src/bdsl/avatar/demo_inputs.py` | Pilot অথবা config-selected split/G0 inputs; read-only version/run/fingerprint checks; লিখিত, not run |
| `src/bdsl/avatar/demo.py`, `src/bdsl/cli.py` | `demo --data`, default pilot50, `--out-root`, CPU checkpoint loading ও fresh output allocation-এর code |
| `tests/test_demo_versions.py` | Default/version rejection, future temporary config, hash invariance, CPU loading ও output checks; not run |
| `configs/data/kaggle400.yaml` | `paths.demo_data_root` ও `paths.demo_state_root`; full desktop state download path config-এ |
| `versions/pilot50/` | Selected VIDEO features/QC, manifests/splits, দুই Model B run, complete পুরোনো demos ও README; raw videos নেই |
| `versions/k400/` | Processed data, metadata-only data folder, তিনটি main run, eval/tables/figures/predictions/avatar ও provenance |
| `versions/README.md`, `HOW_TO_ADD_NEW_VERSION.md`, `RUN_AND_SHOW.md` | Version map, future guide ও commands/supervisor cheat sheet; পাঁচটি নতুন doc-এর তিনটি root-এ |

Original inputs থাকে `work/` ও `kaggle/work/downloads/run1/k400/`-এ; নতুন demo outputs `--out-root` দিয়ে আলাদা রাখতে হবে। `versions/`-এ copy যাচাই হয়েছে; folder untracked, ignore rule এখনো owner প্রয়োগ করেননি। k600 folder/config তৈরি হয়নি।


---

## 2026-11-11 — Active canonical map (supersedes older execution paths)

- versions/pilot50/: features, annotations, pilot metadata, runs, demo, reports, 7 notebooks; engineering_checks/ and history/ keep non-result work।
- versions/k400/: data metadata, processed/, outputs/, 10 notebooks, src/k400 helpers, tools/; engineering_checks/runs/ separate from main results।
- shared/models/: one MediaPipe/VRM asset set; shared/dataset_index/{manifests,splits}/: full-set index।
- Shared engine/config/viewer/tests remain root src/, configs/, web/, tests/; pyproject pytest pythonpath now versions/k400/src।
- configs/data/{pilot50,kaggle400}.yaml select canonical inputs/output roots। Raw video paths remain external; K400_VIDEO_ROOT can specify attached video data separately।
- versions/RUN_AND_SHOW.md: current commands and viewer URLs; HOW_TO_ADD_NEW_VERSION.md: future guide only। k600 not created。
- Old work/kaggle folders now contain deferred redundant files or protected raw data/ZIP; do not use them as active derived-state roots।


---

## 2026-11-11 — Post-cleanup map

Old work/ and root notebooks/ have been removed after all unique data/notebooks moved and redundant pairs were verified. Active pilot50 state/notebooks: versions/pilot50/. Active k400 metadata/processed/outputs/notebooks/helpers: versions/k400/. Shared src/configs/web/tests stay at root; models and full-set index stay in shared/.

kaggle/data/{train,val,test}/videos and kaggle/work/upload/bdsl-k400-933e9032.zip remain protected external raw-data locations. Ignored old helper Python caches may remain in kaggle/src/. Shared reviewer register/convention stay in annotations/; pilot CSV is in versions/pilot50/annotations/.

Actual validation output folders and browser URLs are in versions/RUN_AND_SHOW.md. Default demo roots are versions/pilot50/demo and versions/k400/demo; explicit --out-root wins. k600 has not been created.

## 2026-11-28 - Report deliverables

- CSE499_LaTeX_project/: owner-supplied separate medical capstone report; reused only its
  provided identity/advisor details, NSU logo and bundled Bengali font/licence for the new report.
- CSE498R_LaTeX_project/: new self-contained directed-research manuscript; main.tex/preamble.tex,
  frontmatter/, five chapters and appendices, references.tex/references.bib, vector/PNG figures,
  aggregate data tables, source manifest and independently typeset CSE498R_Final_Report.pdf.
- CSE498R_LaTeX_project.zip: complete report project for Overleaf upload, generated after checks.
- work/report_build/: ignored manuscript, report/figure builders, source/PDF QA and page renders.
  TeX compilation is unverified; BUILD_STATUS.txt and README_OVERLEAF.md state the actual build route.

## 2026-11-28 - Revised report map (supersedes earlier report layout)

- CSE498R_LaTeX_project/: five template chapters, original-style front matter, 21 figures,
  18 tables, 17 references, 65-page independently typeset PDF and native editable DOCX.
  No appendix or separate abbreviations source remains in the active report.
- figures/actual_outputs/: eight untouched saved k400 plots, five decoded saved-video plates and
  two paired-data preparation previews. data/actual_image_provenance.json maps source hashes.
- fonts/: actual Times New Roman files for the owner's private report and existing Bengali font.
- data/template_format_specification.json: extracted section/default/style measurements.
  data/report_validation.json and FILE_MANIFEST.json: checks and final payload hashes.
- work/report_revision/: ignored manuscript/builders/template inspection, output inventory,
  65-page QA renders and final verification. v1_checkpoint/ retains the preceding report archive.

## 2026-11-28 - Actual VRM report output map

- versions/report_captures/2026-11-28/: 15 actual PNG canvas captures plus per-image JSON metadata,
  covering saved k400 test indices 1255,1863,2513,3061,3232 at three times each.
- CSE498R_LaTeX_project/figures/avatar_outputs/: original PNG copies, five paired avatar/skeleton
  plates and a temporal plate. data/avatar_capture_provenance.json retains source hashes.
- CSE498R_LaTeX_project/frontmatter/: editable positioned TeX based on original template paragraph
  order and spacing; data/front_layout_validation.json records the placements.
- CSE498R_LaTeX_project/ and ZIP: requested PDF plus Overleaf source/assets only; unrendered native
  DOCX is retained internally in work/report_final3/native_reference.docx, not delivered.
- work/report_final3/: ignored builders, original/template comparison, report-only capture server,
  final 68-page renders/QA and prior report checkpoint. Project viewer/source remains unchanged.
