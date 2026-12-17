# test_log.md — What Was Tested + Results

## 2026-12-17 (later) - Renamed Lab PC folder `bdsl_avatar_lab` (Windows desktop, CPU only)

- Audit (read-only script): no Python module of the package is unused; no broken file reference in
  the guides (the few unmatched paths are test inputs, optional files or a main-project comment);
  every file of the old junk folder has an identical copy in agent_docs/lab_pc_build_history,
  work/paired_dataset or versions/full_v1, or (the two old guides) an older version in Git `2e22965`.
- After the moves and renames: `pytest` in `bdsl_avatar_lab` **168 passed, 0 failed** (31.9 s);
  `python -m labpc check --quick`: Settings, MediaPipe, Raw dataset folder (5010 of 5010), Dataset
  spreadsheet, Model A input sentences (3378 -> 3378, as tested), Avatar all PASS (Overall WARN only for
  Windows/no CUDA). Old names left only where intended. `COPY_CHECK.sha256`: 117 files, COPY OK.
- After shortening `docs/` (12 -> 5 files) and moving the developer records to `src/bdsl/`: pytest
  **168 passed** (30.6 s); `COPY_CHECK.sha256` 112 files, COPY OK; no workspace or cache folder left
  in the package. Web files checked for Windows-only parts: none (Bangla fonts start with Noto Sans
  Bengali / Lohit Bengali; libraries from jsDelivr or `web/vendor`).
- README commands in Git Bash (GNU bash + coreutils; WSL is not installed here) on a fresh copy of the
  112 listed files: step 1 `COPY OK`; step 2 chmod exit 0; `bash -n` OK for all 15 scripts; steps 4,
  5, 6, 8, 9, 10, 11, 13 without setup each exit 1 with "bdsl_avatar_lab/.venv is missing. Run
  ./setup.sh first."; `bash run_all.sh --status` -> "Nothing has been set up yet"; one appended byte
  -> `README.md: FAILED`. NOT run: `setup.sh` and anything after it on real Ubuntu. Then pytest 168
  passed; COPY_CHECK 112 files, COPY OK.

## 2026-12-17 - Lab PC inputs from raw videos + FinalSheet2 only (Windows desktop, CPU only)

VERIFIED here = ran on the Windows build PC (`D:/sign_avatar_cse498r/.venv`, Python 3.12.13, torch
2.14.1+cpu, mediapipe 0.10.35) and the result was seen. Nothing ran on Ubuntu or a GPU.

- Sentence generator port (`lab_pc/src/labpc/sentences.py`) against the November 2026 output
  (`work/paired_dataset/FinalSheet2_paired.csv`), per meaning before the new uniqueness step:
  3,378 meanings, 0 different sentences, 0 different types, 0 different final marks. After the
  uniqueness step: 3,378 different sentences; 37 meanings keep their own words; 33 near-duplicate
  groups; 348 hand-written fixes used; 67 meanings flagged for a video check; rows 1,541 expanded /
  3,469 same_as_gloss; fingerprint `a36a390fcc5d2de31523f42903b27f5351024b3297196ecf964bfdfd7284e970`.
- Exposure list: kaggle400 subset 400 + pilot50 50 + public sample 50 = 485 different videos; all
  flagged in the November draft (798 rows after grouping).
- Real dataset, scratch workspace, no MediaPipe (inputs -> pairs -> manifest -> split): 5,010 videos
  hashed and probed in 275 s; 3,456 different recordings; 3,339 groups; split train 3,940 / val 612 /
  test 458; 0 groups across sets (video hash, meaning, input sentence, group); 798 rows in groups with
  earlier-used videos, 0 of them in test; colour cluster 3456-3458 (+ copies 5096, 5100, 5102) all in
  one set.
- 40-video chain (scratch workspace, CPU): prepare --subset 40 PASS in 2.6 min (inputs step, 40/40
  MediaPipe, 0 failed, split 32/8/0); train --quick seed 42: 4 runs completed in 5.2 min; evaluate:
  PARTIAL report in 3.1 min; export 73 files incl. `inputs/`, `sha256sum -c` EXPORT OK; `--final`
  refused for the subset; status OK. `labpc verify --e2e` on the subset: PASS (page, demo, Study
  results, examples, Generate with all three families, reference + video streaming, 400 for
  non-Bangla, 403 for other origins). Browser not re-opened (app code unchanged since 2026-12-16).
- `lab_pc` pytest (Git Bash on PATH, `BDSL_VIDEO_DIR` = the video folder): **168 passed, 0 failed,
  0 skipped**, twice (34.1 s, 31.8 s). New: `tests/test_inputs.py` (12 tests) and a test that nothing
  outside `junk_lab_pc` refers to the moved files; one test about the old shipped reference split retired.
- `COPY_CHECK.sha256` rebuilt: 117 files, junk excluded, LF; `sha256sum -c` COPY OK. Real home ledger
  `~/.local/share/bdsl_lab_pc` absent (tests never touched it).

## 2026-12-16 - Complete local workflow: video names, final-test record, results view, export (Windows desktop, CPU only)

VERIFIED here = ran on the Windows build PC (`D:/sign_avatar_cse498r/.venv`, Python 3.12.13, torch
2.14.1+cpu, mediapipe 0.10.35) and the result was seen. Nothing ran on Ubuntu or a GPU.

- Inspection: `lab_pc/Keggel 400/` = kaggle400 run 1 (11 notebooks with outputs, 1,285 files, 558 MB);
  1,266 output files byte-identical to `OUTPUT_HASHES_run1.csv` (0 differences, 1,182 listed files
  not in the folder); `RESULTS_SUMMARY.md` identical to `versions/k400/outputs/RESULTS_SUMMARY.md`.
- Bug found and fixed: the raw video folder holds 5,010 `.mp4` files named by Index 0-332 and
  784-5460 (measured: 4,559 of the names `0.mp4`...`5009.mp4` exist; 451 files are `5010.mp4`...
  `5460.mp4`). `pipeline.numbered_mp4` counted `range(5010)`, so `bash run_all.sh` step B would
  have reported 4559 of 5010. After the fix `python -m labpc find-videos` on the real folder:
  "5010 of 5010 dataset videos found"; `check --quick` rows "Raw dataset folder ... 5010 of 5010"
  PASS and "Dataset spreadsheets ... owner-confirmed versions (SHA-256 checked)" PASS.
- Measured: video folder 71,206,505,652 bytes (66.3 GiB); all names lower-case `.mp4`; shipped
  `FinalSheet2.xlsx` SHA-256 `15348b36...` = the original and the copy in the video folder.
- `lab_pc` pytest (Git Bash on PATH, `BDSL_VIDEO_DIR` = the Windows video folder): **156 passed,
  0 skipped**, 27.5 s (baseline before the changes: 142 passed). New tests: real video names from
  the shipped manifest, incomplete copy stops with the missing names, dataset/spreadsheet checks,
  the home-folder final-test record (refuses a second attempt, never overwrites), study results
  (test hidden until COMPLETE), figure routes (incl. `+` names and traversal attempts), export with
  checksums, status lines, new launcher and guides present.
- Engineering chain on a 40-video subset (scratch workspace, scratch final-test record): prepare
  PASS 1.6 min (MediaPipe 40/40, 0 failed, 4 processes); `train --quick --allow-cpu --seeds 42`:
  4 runs completed in 4.3 min (Progressive 4.1 min); `evaluate`: PARTIAL validation report (4 of 12
  runs) in 3.3 min; `export`: 70 files, 89.4 MiB, `sha256sum -c` EXPORT OK; `evaluate --final`:
  refused ("An engineering subset workspace never uses the test set"); `status`: new lines shown.
  ENGINEERING SUBSET, never results.
- Browser (in-app pane, app on port 8771 with the subset models, stopped afterwards): found and
  fixed a second bug (learning-curve figure names contain `+0000`; the route returned 404); after
  the fix all 13 figures 200; Study results: status chips, Validation tab (motion table with
  intervals, Model A table, figures), Final test tab ("has not been run" message), training table
  (4 of 12 completed); Generate on the example sentence: three Model output panels (Test model),
  Reference panel, Details, Progressive 60-second-limit notice (expected for 3-epoch models).
- No test wrote the real home-folder record (`~/.local/share/bdsl_lab_pc` absent). Cache folders from
  the runs removed; `lab_pc/COPY_CHECK.sha256` regenerated: 139 files listed, Git Bash
  `sha256sum --quiet -c` COPY OK; 140 files, 25 folders, 39.7 MB without `Keggel 400`
  (1,425 files, 571.7 MB with it).
- NOT TESTED: anything on Ubuntu or a GPU; setup on the Lab PC; full preparation, training,
  validation, freeze and final test.

## 2026-12-15 (later) - One-command run and UI redesign (Windows desktop, CPU only)

- `lab_pc` pytest: **142 passed**, 0 skipped, 29.2 s. New `tests/test_run_all.py` (8): worker count,
  GPU plan (two cards, Progressive alone; busy card skipped; none), video search and config write
  with comments kept, step order and resume with fake steps, stop at a failed step, no GPU, launcher
  never uses `--final`/`--freeze`. `tests/test_app.py` updated for the new labels and messages.
- Real `python -m labpc run-all` on the prepared 40-video subset (scratch workspace): step 1 skipped
  (already prepared), step 2 started a real `train --check`, which failed with "PyTorch cannot see a
  CUDA GPU" (expected here); the run stopped with the log tail; status showed `gpu_check: FAILED`.
- `bash -n` on all 14 scripts PASS; `bash run_all.sh --status` without a .venv prints the setup hint;
  an unknown option exits 2.
- Browser (in-app pane, local server on port 8765, stopped afterwards): new top bar and status pill
  ("Test models ready"), input card, loading state, three model cards with chips and progress bars,
  Details tables, "Please enter text in Bangla." for English input, demo card.
- PyPI check (read-only): mediapipe 0.10.35 has `py3-none-manylinux_2_28_x86_64`; newest 1.4.0 (2026-12-11).
- `lab_pc/COPY_CHECK.sha256` regenerated: 130 files listed, COPY OK; 131 files, 25 folders, 40 MB.
- NOT TESTED: anything on Ubuntu or a GPU; `run_all.sh` steps A-D on Linux.

## 2026-12-15 - Lab PC audit fixes (Windows 11 desktop, CPU only)

VERIFIED here = ran on the Windows build PC (`D:/sign_avatar_cse498r/.venv`, Python 3.12.13, torch
2.14.1+cpu, mediapipe 0.10.35) and the result was seen. Nothing ran on Ubuntu or a GPU.

- `lab_pc` pytest (`BDSL_VIDEO_DIR` = the Windows video folder): **132 passed, 0 skipped**, 2 warnings,
  25.5 s. New `tests/test_lab_pc_hardware.py` (20 tests): GPU choice with synthetic two-RTX-3090
  lists, settings validation, per-model locks, 3 concurrent registry writers, mount lookup, storage
  check, browser guard, launcher/installer content.
- Registry lock evidence: the same 3 writers x 25 rows without the lock kept 32 of 75 rows (one
  permission error); with the lock 75 of 75.
- `bash -n` on all 13 shell scripts: PASS. `scripts/check_system.sh` ran under Git Bash: storage and
  tools sections print; GPU section says no nvidia-smi (expected here).
- `python -m labpc check --quick` (scratch workspace): runs; new "Workspace storage" row PASS; WARN
  only for "not Ubuntu" and "no CUDA". `train --help` lists `--gpu`.
- `prepare --subset 40 --workers 4` with the real videos, scratch workspace: PASS; MediaPipe 1.8 min;
  40/40 video bytes identical to the Windows list; 40/40 same frame counts; same mean coverage
  (body 1.0, left hand 0.7774, right hand 0.462, face 0.9991). ENGINEERING SUBSET, not a result.
- `train --quick --allow-cpu --device cpu --seeds 42` on that subset: all 4 models completed 3 epochs
  (Progressive about 1.5 min per epoch on CPU); lock files released. Engineering only, never results.
- App in the in-app browser (two local servers, ports 8765/8766, stopped afterwards): empty workspace
  shows "DEMO ONLY: dataset not prepared yet" and the labelled demo; subset workspace shows
  "ENGINEERING TEST MODELS ...", three MODEL PREDICTION panels, DATASET REFERENCE avatar and
  REFERENCE VIDEO for validation Index 2601, the word table, a 60-second-limit notice for the 3-epoch
  Progressive model, and "Please type Bangla text ..." for English input.
- `lab_pc/COPY_CHECK.sha256` regenerated: 131 files listed; `sha256sum --quiet -c` COPY OK here;
  132 files, 26 folders, about 40 MB; no `workspace`, `.venv` or `__pycache__` in the folder.
- NOT TESTED: anything on Ubuntu, `nvidia-smi` with two GPUs, PyTorch CUDA, two jobs on two GPUs,
  `/proc/mounts` on the Lab PC, Firefox, the full dataset.

## 2026-12-14 - Lab PC folder build checks (Windows 11 desktop, CPU only)

VERIFIED here means it ran on the Windows build PC and the result was seen. Nothing below ran on
Ubuntu or a GPU. Details: `lab_pc/agent/VERIFICATION_STATUS.md`; saved evidence in
`lab_pc/docs/verification_evidence/`.

- `lab_pc` pytest: 112 passed, 0 skipped, 2 warnings, 26.33 s. Includes a real-clip MediaPipe test
  and `bash -n` on 13 shell scripts. Import of all 51 modules (39 `bdsl`, 12 `labpc`): PASS.
- Preparation chain on a 30-video real-data subset: PASS. 30/30 videos byte-identical to the
  Windows list; frozen split kept (recomputing would move 0 rows); 30/30 features, 0 failures;
  features identical to the Windows feature set (frame counts and coverage); MediaPipe about
  1.2 min with 4 processes. ENGINEERING SUBSET, not a research result.
- `train --check` (engineering check, 4 models, CPU): PASS, including resume to the exact step and
  loading the best checkpoint. Progressive Transformer 310 s; the other models 2-4 s each.
- `train --quick --seeds 42` on the subset: completed; validation scores identical over two runs.
  Engineering only, not a result.
- `verify --e2e` app server check with the subset models: 17/17 PASS.
- Browser check in the in-app Chromium pane (demo, four panels plus the video, speed ratio,
  pause/replay, error messages, layout): PASS. Git Bash run of the shell launchers: PASS.
- After the Ubuntu guide edits: `test_portable` 31 passed. `git add --dry-run` showed that no data,
  model or workspace file would be added.
- NOT TESTED: Ubuntu installers (apt, uv, PyTorch selection), any GPU run, the full dataset,
  Firefox, `scripts/vendor_web_libs.sh`.

## 2026-12-14 - Session close checks

- `sha256sum --quiet -c COPY_CHECK.sha256` in `lab_pc/`: COPY OK. Folder: 129 files, 26 folders.
- SHA-256 rechecked: `dataset/initial_dataset/FinalSheet2.xlsx` and its copy in
  `lab_pc/data/metadata/` are both 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c;
  `work/paired_dataset/FinalSheet2_paired.xlsx` and its copy are both
  5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15. Source data unchanged.
- Official sources checked (read only): PyTorch 2.14.1 Linux cp312 wheels exist for cu130 and
  cu126, not cu128; CUDA 13.x needs NVIDIA driver 580 or newer; CUDA 12.x minor-version
  compatibility needs 525 or newer.
- The ignored `work/registry.csv` was not changed: these were engineering checks, not experiments.

## 2026-11-30 - Commit/push all visible pending files

- Owner confirmed public release of report contributor names/IDs and font/report materials.
- `git add -A` staged 169 remaining non-ignored files (62,513,213 bytes). Protected ignored feature,
  checkpoint, video, workbook and model artifact extensions were not staged.
- Text whitespace check PASS, excluding binaries and bundled OFL license text. Credential scan PASS
  for staged text. The Base64 source snapshot had an AWS-key-shaped regex false positive as encoded
  text; after decoding, all 142 archive members were checked and no credential-like literals or
  secret-file names were found.
- `git commit` PASS: `9918b78ff2cbf03a6b1fa271c236655cfa3fdc6f`; pushed to `origin/main`.
  Remote ref matched local HEAD. No runtime tests were run.
- CSE499 project directory was absent from the workspace. Kaggle repair/V2 actual execution remains
  NOT_RUN.

## 2026-11-30 - Scoped commit/push verification

- Staged 139 files from the approved project scope. `git diff --cached --check` PASS after removing
  trailing blank lines from eight newly staged Markdown files.
- Credential-pattern scan found no matches. Staged-path/extension audit PASS: excluded report
  bundles, private recovery input, AGENTS.md, report captures, data/workbook/video/checkpoint/model
  artifacts were not staged.
- `git commit` PASS: `fcd649f46f45d27652228634f35aae1c3aa854e3`; pushed `main` to `origin/main`.
- Remote `refs/heads/main` matched the local HEAD exactly after push. No tests/runtime jobs were run
  for this Git-only task. Kaggle repair/V2 remain NOT_RUN.

## 2026-11-30 - Documentation-only session close; Kaggle repair/V2 NOT_RUN

- OWNER-REPORTED: neither `KAGGLE_TRANSPORT_REPAIR_20261129` nor
  `KAGGLE_READY_V2_20261129` has been run on Kaggle. Do not infer repaired preflight success.
- INSPECTED with PowerShell `Get-Content` / `Get-ChildItem` / `Select-String`: session protocol,
  current memory/status files, repair README/ledger, V2 README and saved verification records,
  existing kit/archive locations and registry format. `git status --short` read the existing dirty
  tree; unrelated work was preserved. `rg` was unavailable, so searches used `Select-String`.
- HISTORICAL RECORD READ, NOT RERUN: repair ledger reports 14 local transport checks PASS.
  V2 `VERIFICATION.json` reports 17 local regressions, zero failures/errors, ten notebooks with
  three code cells compiled each and zero cells executed. It explicitly records cloud/training
  NOT_RUN, final_test NOT_ATTEMPTED and actual installation NOT_PERFORMED.
- Previously verified 3,456-feature preparation/package PASS remains prior evidence; no new
  full feature/package audit was performed for this memory update.
- Current-session checks are limited to document readback/consistency and existing path presence.
  PASS: all nine updated documents name both kits, the 2026-11-30 handoff and NOT_RUN status;
  all eight checked restart paths exist. Targeted `git diff --check -- agent_docs/...` exit 0,
  with existing CRLF-to-LF notices only. No current runtime-test PASS is claimed.
  No Python/pytest, notebook cell, GPU benchmark, preparation, training, inference, evaluation,
  installation, download or upload was run. No final-test attempt or Git commit/push occurred.
- Updated status files point to current_task.md: paused now; next session follows the owner's
  new direction, optionally resuming at V2 preflight. No new research metric is recorded.

## 2026-11-29 morning - Recover overnight interruption and validate saved features

- MEASURED owner run 20261129T004353020: 310 pytest tests PASS in 49.60s. This now verifies the
  previous Windows replacement/cache patch, unlike the older 304-pass evidence.
- P03 manifest/split PASS: 5,010 rows, 3,456 unique videos, zero per-hash normalized label conflicts;
  split 4,051/583/376 rows, 3,339 blocks. Source read-only; no model scoring.
- No final operator verification.json. Last feature 02:58:35 local; Windows System log ID41
  records an unclean reboot at 02:59:04 and another near 04:02. Exact cause UNKNOWN.
- Independent installed-Node NPZ/NPY audit: 1,103 files/128,528 frames PASS, 2,353 remain;
  four extraction code fingerprints verified. Audit report audit_20261129T081028739/feature_audit.json.
- Five copied-derived-fixture audit checks PASS: valid accepted, truncated ZIP/NaN/bad CRC rejected,
  original feature unchanged. No original arrays/source recordings modified. Final CRC-enabled
  full audit: audit_20261129T082246702/feature_audit.json, all 1,103 files PASS.
- Five PS parser checks PASS; background launcher DryRun PASS (no process/sleep change); status
  command reports 1,103/3,456 and no active recorded background job. Actual resume NOT_STARTED.
- Separate native idle-sleep request/release checks both PASS; request released immediately,
  no persistent power-plan change. This does not prevent a shutdown or reboot.
- Measured previous timing mean 7.00353s over 1,101 rows, zero saved failure rows. Estimate missing
  extraction 4.58h at unchanged speed; QC/preprocess/package overhead UNKNOWN.
- Compared 108 Python/config payloads to previous code bundle: zero differences. Required package
  distribution metadata found (including matplotlib); importability not newly tested.
- Agent Python retry still fails uv child spawn (error 5). Four protected workbook/old-lock hashes
  unchanged. No cloud action, final attempt, install/download or new ML result.
- New scripts: audit_full_v1_features.ps1, test_full_feature_audit.ps1, start_full_v1_background.ps1,
  status_full_v1.ps1; operator gains ResumeAndPackage/KeepAwake/live status. Extractor source unchanged.
- Detailed command/evidence ledger: inspection_logs/2026-11-29_overnight_recovery.md.

## 2026-11-29 - Actual P02 PASS, manifest replacement FAIL, bounded recovery patch

- Inspected newer owner Prepare run work/full_v1/operator/20261129T001658703/verification.json.
  Pytest MEASURED 304 passed in 47.35s; actual pairs exit zero, P02 status PASS. Manifest exit two:
  WinError 5 replacing .manifest_cache.json.11344.tmp -> manifest_cache.json.
- MEASURED actual pairing rows 5,010; types 1,548/3,462; normalized unique glosses 3,378; zero
  type reclassifications. Four protected workbook/historical-lock hash checks PASS unchanged.
- MEASURED cache parse: 1,342 saved records, 668,512 bytes, readable, IsReadOnly false.
  No full manifest/data freeze/features inventory; no extraction/training/final scoring.
- Agent Python retry still fails uv child spawning, permission denied (error 5).
- Wrote bounded os.replace retries only for Win32 5/32/33 and batched cache persistence, preserving
  destination on permanent failure. Six new regression cases NOT_RUN; no claim of a current passing suite.
- Added PrepareAndPackage action; PowerShell parsing/check result and bundle hashes recorded in
  agent_docs/inspection_logs/2026-11-29_p00_p16_completion_and_manifest_fix.md.
- Wrote complete P16 guide/ten-notebook handoff: 13 payloads, 48,024 bytes, ZIP payload hashes PASS;
  guide handoff is not the feature upload dataset. Guide operation/cloud run NOT_RUN.

## 2026-11-29 - Owner Verify PASS: 304 tests and notebook compilation

- Inspected actual saved owner report/logs under work/full_v1/operator/20261129T000908685.
- MEASURED pytest: 304 passed in 51.35s, exit zero. Python launch and full CLI help exit zero.
  Notebook schema/ordinary Python code compilation: PASS, ten notebooks; zero cells executed.
- All four protected workbook/old split/final-lock hash checks PASS, unchanged.
- MEASURED comparison to delivered handoff ZIP: 130 source/config/helper/viewer/notebook files,
  zero changed/missing payloads. No new implementation change was made in this acceptance step.
- Saved acceptance.json next to the original immutable verification.json. Added engineering-only
  OWNER_VERIFY_PASS registry record; eight total rows, zero new research runs.
- Agent Python retry still exits one: uv trampoline failed to spawn child, permission denied
  (os error 5). Owner terminal availability is independently measured by its successful run.
- Full source extraction/QC/data freeze, actual Kaggle execution, training, final scoring and human
  review remain NOT_RUN/NOT_PERFORMED. Next: existing owner-PC operator -Action Prepare.
- Command ledger: agent_docs/inspection_logs/2026-11-29_owner_verify_acceptance.md.

## 2026-11-28 - P02-P16 source and notebook handoff; runtime acceptance pending

- Commands and real results: agent_docs/inspection_logs/2026-11-28_full_v1_batch.md.
- MEASURED tools/build_full_notebooks.ps1: ten operational notebook files written and JSON parsed.
  Record: work/full_v1/notebook_json_checks_20261128.json. Python cell compilation/execution NOT_RUN.
- MEASURED node --check web/avatar_viewer/viewer.js and comparison_viewer.js: exits zero.
- MEASURED tools/test_p01_native.ps1: five checks PASS; current dated native_checks JSON retained.
- MEASURED git diff --check: exit zero with existing CRLF warnings, no whitespace failure.
- MEASURED tools/run_full_v1.ps1 -Action Verify: FAIL at python_launch, actual uv error 5
  permission denied. Report work/full_v1/operator/20261128T235015989/verification.json.
  Pytest and later operator commands did not run. No passing batch suite is claimed.
- Same report verifies four protected source/paired workbook and k400 split/final-lock hashes unchanged.
- Fresh saved-XLSX/CSV verifier PASS: MEASURED 5,010 rows, no blank inputs, type counts
  1,548 expanded / 3,462 same_as_gloss; 100 review samples, 3,456 video hashes, 3,339 blocks.
  No actual meaning/video review or model metric was generated.
- New full-study tests written, NOT_RUN: pair mapping/copy type, connected leakage/exposure groups,
  final-only data access, feature schema/privacy/transport, train-only masked scaler, complete buckets,
  all motion families/backward/native length, causal decoder/counter, derivatives/units/block CI,
  once-only attempt, exact/unavailable semantic references and checkpoint resume equivalence.
- No research training, final evaluation, feature extraction, human review, model/dependency download,
  upload or public Git action occurred. P01's historical 266-pass result predates the new Python code.
- Final handoff ZIP: MEASURED 137 payloads, 399,244 bytes, every archived payload size/SHA PASS;
  SHA-256 8c45210240043a1d8a208eba84b679fd3c64a29ae6253b54fe6846941f115cb5.
  Source/notebooks only; feature package NOT_CREATED. Global registry now seven rows including
  one new engineering-only handoff record; zero new research runs. Final four protected hashes match.

## 2026-11-28 - Git warning wrapper fix and cumulative P01 completion

- MEASURED saved owner verification_20261128T215430580: Python/environment/source snapshot
  PASS; pytest 266 passed in 44.72s. Original wrapper FAIL occurred on Git CRLF stderr warning.
- Independent Git check exited 0. New native-capture helper logs stderr and uses real exit status.
  Initial helper regression found LASTEXITCODE local shadow; corrected scope and all five PS/native
  checks passed, including real whitespace error returning nonzero (observed exit 3).
- No Python code changed after the passing suite. Compared original source manifest to live files:
  only verify_p01.ps1 changed among its 98 payloads; two new PS helpers separately tested.
- Source snapshot now pins 100 current payloads; all archived payload hashes verified. SHA-256
  6b454c58214d47d3ab01d0be14bf28860d20d49e45f933f8fadf70f684782aaf.
- Protected original/paired workbook and split/final locks unchanged; original FAIL report retained.
  completion_20261128/completion.json PASS is cumulative component evidence; full wrapper replay
  after fix NOT_RUN. No passing replay or model result is claimed; no extra Python suite rerun.
- Exact commands/outcomes: inspection_logs/2026-11-28_p01_git_warning_fix.md.

## 2026-11-28 - Owner P01 suite failure and empty-B1 logging correction

- MEASURED saved owner run work/full_v1/foundation/verification_20261128T213930353/:
  Python launch/environment PASS; pytest 265 passed, one failed in 50.82s.
- Failure: tests/test_gloss2motion.py::test_overfit_one_clip_and_outputs. Safe B1 pool is empty,
  evaluate_all omitted mpjpe_body in the empty summary, and final logging raised KeyError.
- Fix: preserve the metric schema with NaN for unavailable results; print B1 unavailable and
  available/total counts. Strengthened existing one-clip and empty-coverage regression assertions.
- Post-fix focused command attempted; assistant interpreter exited 1, permission denied before
  pytest started. Post-fix tests remain NOT_RUN here. No successful rerun inferred from the patch.
- Exact commands and outcomes: inspection_logs/2026-11-28_p01_b1_logging_fix.md.
- Source/paired/old-lock preservation checked separately; no real-data training/test scoring,
  installation, model/data download, upload, video copy, commit or push by this correction.

## 2026-11-28 - P01 implementation; Python runtime acceptance incomplete

- Consolidated delivery built/verified: 20 payloads plus manifest, MEASURED 896,198 bytes, SHA-256
  4e5698ced45a09546777a1681106cf927faf55598dba3f3cad7585a0ff21d3e4.
  A final doc patch missed wrapped progress context; readback confirmed no partial change,
  corrected patch succeeded. No source/runtime result was changed by the patch correction.
- The first bundle is superseded: final readback caught a manually copied split-lock hash typo
  in its report/check constant. Actual hashes still equal initial measurements. Corrected the report,
  switched the check to recorded initial values and built a fresh v2 bundle; no source/lock edit.
- Final strict retry exit 0: protected hashes, source/archive/98 live payloads, registry history,
  current ADR references, ignored state and git diff --check PASS. Corrected v2 bundle: 896,655 bytes,
  20 payloads plus manifest, SHA-256
  7db1ba02898d731c836bb76caf2b45dc2119c8d6f0fe1890f8915ff2e0d6965f.
  Python acceptance remains INCOMPLETE; no ML test/metric substituted for these filesystem checks.

- Owner go after the walkthrough records plan/P01 approval (ADR-0045). Implemented source/hash/
  registry/policy/B1/state-order foundations and added focused regressions; later trainers pending.
- MEASURED: PowerShell scripts parse; strict git diff --check passed; source/paired workbook and
  historical split/final-test locks unchanged. New state paths ignored, Python LF attributes and
  workbook binary treatment checked. No Git staging/renormalisation/commit.
- Existing Python/uv launch failed (permission denied, os error 5; default cache first failed
  os error 183). Direct base Python denied; py launcher found no installed Python. Configured
  runtime helper/managed Node failed. No install or security/ACL change attempted.
- Existing suite attempt via offline/no-sync uv exited 1 before pytest. tools/verify_p01.ps1
  exited 2 at Python launch and wrote a real failure report. Tests/imports/device inventory and
  new Python snapshot command are UNKNOWN/NOT_RUN. No passing Python test count is claimed.
- PowerShell/.NET fallback created source review ZIP: MEASURED 98 allowlisted source files plus
  manifest, exact archive payload hashes verified. SHA-256
  7c059f268d3650528c10a626f8870b7a9dbd61f2e4c2dd7a049395b9c0b3504d.
  New regression file contains 14 test-function definitions, not a collected/passed count.
- Global registry preserves three report rows plus one engineering attempt; no ML experiment.
- See P01_IMPLEMENTATION_REPORT.md and the exact command ledger:
  [P01 commands](inspection_logs/2026-11-28_p01_commands.md). Runtime acceptance remains open.
- No extraction, real-data training/inference/final scoring, rendering, human review, package
  installation, model/data download, upload, video copy, commit or push.

> Records what we tested or verified, how, and the result, including failures. This makes progress
> verifiable.
>
> Template for each entry:
> ```
> ## YYYY-MM-DD — <area/module> — <what was tested>
> - Setup: <how it was tested; tools/versions; environment; data used>
> - Metric(s) / checks: <what was measured or verified>
> - Result: <the numbers / pass-fail / observations>
> - Notes: <what helped or hurt; errors; next idea>
> ```

---

## 2026-11-28 - CSE498R report source, evidence and PDF validation

- Scope: owner-authorized report creation. Read CSE498R template, supplied CSE499 source metadata,
  project memory, code/config and historical outputs. Research source PDFs were not processed.
- Evidence audit: read-only checks matched 18 frozen-experiment hashes and 44 table/figure files;
  132 rows across the retained CSV/Markdown/TeX representations had no numeric mismatch.
- Output: 46 PDF pages; five core chapters, three appendices, nine figures, ten tables and
  17 references. All 15 TeX files have their included files and cited/reference keys available.
- PDF/source checks: missing inputs 0, missing references 0, missing citations 0, unresolved
  manuscript markers 0. All pages rendered to PNG; contact sheets and detailed equation/table
  pages reviewed. Replaced an unsupported quaternion-product glyph. Remaining report strings
  have glyph coverage in the selected Times New Roman font.
- Final package checks PASS: balanced TeX environments/braces; out-of-margin PDF text characters 0;
  51 archive files, CRC and all manifest-listed payload hashes verified. PDF 1,376,910 bytes;
  ZIP 2,951,220 bytes. The two requested deliverables were saved successfully. A preliminary
  transfer-helper tools/list network failure occurred before any prepare/write operation.
- Failures recorded honestly: Tectonic first could not create its default cache; a writable
  TECTONIC_CACHE_DIR exposed the absent offline TeX bundle. No successful compilation occurred.
  Initial report-builder quoting and TableOfContents string-page errors were corrected; Unicode
  console encoding errors were avoided with ASCII-safe JSON output. PDF produced via ReportLab.
- Corrected review findings: exact extraction order, Model A validation decoding, diversity's
  reference-motion denominator, masks for diagnostics and explicit hand-energy interpretation.
- No ML run/test evaluation or new score; no package installation, model download or Git action.
  Existing pending phase gates remain. Exact generation commands/results are recorded in
  agent_docs/inspection_logs/2026-11-28_report_commands.md; QA is in ignored work/report_build/qa/.

## 2026-11-28 - Kaggle owner walkthrough and notebook inventory

- Delivery content checks PASS: expected walkthrough topics present; historical notebook count ten;
  full_v1 notebook/package paths absent; global registry zero model rows; previous review ZIP hash
  unchanged. Initial composite command hid a diff --check EOF-blank-line failure; corrected it and
  used an explicit native exit-code check for the strict retry recorded in the ledger.

- Owner requested practical explanation before plan/P01 approval; no implementation permission.
- MEASURED read-only inventory: ten historical ipynb files under versions/k400/notebooks/;
  kaggle/notebooks/ absent; proposed full_v1 notebooks and Kaggle package paths absent.
- Read proposal 06 notebook/package/runtime/render contracts and project memory. Created
  agent_docs/KAGGLE_OWNER_WALKTHROUGH.md. All new notebook filenames/interfaces remain proposed.
- rg commands failed because rg is unavailable; PowerShell Select-String/Get-ChildItem used.
  One multi-file tracking patch missed exact context and made no partial mutations (readback).
- Official Kaggle search checked dataset privacy, Add Input and clean saved executions. Direct
  docs returned no readable body. No actual account UI operation or model/data action performed.
- Exact shell commands/results and checks:
  [walkthrough inspection ledger](inspection_logs/2026-11-28_kaggle_walkthrough_commands.md).
- No training, extraction, inference, rendering, human review, experiment, dependency install,
  project/model payload download, upload, commit or push. Global model registry unchanged.

## 2026-11-28 - Consolidated full proposal 06 and local review bundle

- Owner requested everything together immediately; ADR-0044 supersedes further serial questions.
  Remaining optional defaults/settings are proposals, not silently accepted decisions.
- Created research/design_proposals/06_full_dataset_kaggle_execution_plan.md. MEASURED static
  validation PASS: 18 parts with all 11 required planning fields, 48 balanced code-fence lines,
  zero trailing whitespace, 62,651 bytes. Existing/proposed command status explicitly distinguished.
- Inspected source/metrics/normalization/configs, Phase 1 fixes and saved provenance. No current
  benchmark or model evaluation. Code confirms mixed body/hand/face units; plan reports them
  separately and proposes mask-aware derivatives and native-duration validation.
- Primary docs checked for Kaggle, LaBSE, Gradio and reproducibility. Gradio direct page failed;
  official repo/search used. Kaggle dataset direct text empty; official-domain search used. No
  account UI action, install, model download, upload or Git mutation.
- Initial tracking patch failed to match wrapped context; readback showed no partial changes,
  targeted patches succeeded. Exact commands/results/web outcomes in the consolidated section:
  [Phase 2 follow-up ledger](inspection_logs/2026-11-28_phase2_followups_commands.md).
- Created local work/export/BDSL_PLANNING_REVIEW_2026-11-28.zip with plan, existing paired
  workbook/CSVs/review/split/provenance and README/manifest. MEASURED 11 payloads plus manifest,
  577,496 bytes, all archive payload hashes match; ZIP SHA-256
  c0f75c1171d6147beaeb8c43069d514742ea620bd90d0baf98e7c30cae0f2041.
- Original workbook, paired workbook and historical test-lock SHA-256 matched saved values.
  No original raw workbook/video copied into bundle; no raw videos/images/face mesh/features/
  checkpoints or personal reviewer data included. This is a review bundle, not implemented Kaggle code.
- No new training/extraction/model/video runtime, human review, experiment or metric. Global registry
  unchanged. Next: one plan review; implement only P01 after plan approval and its owner go.
- Final delivery readback PASS: plan/amendment references and ZIP hash match; registry zero rows;
  proposed CLI absent as labelled, ZIP/registry ignored, tracked implementation/source-workbook
  diff empty; git diff --check exit 0 with existing line-ending warnings. No unapproved runtime action.

## 2026-11-28 - Owner-only private package scope selected

- Owner chose A; ADR-0043 accepts planned derived motion/text/metadata/code categories with private
  owner-only access. No actual upload, package verification or cloud sharing/access change.
- Seven shell documentation/source reads exited 0. Exact commands/results in the package section:
  [Phase 2 follow-up ledger](inspection_logs/2026-11-28_phase2_followups_commands.md).
- MEASURED source/CLI inspection: Model B text mode uses sentence_norm and gloss mode uses G0;
  the new synthetic Bangla_Sentence/Names mapping remains unimplemented. No inference run.
- Read the primary Progressive Transformer abstract for direct/gloss-intermediate configurations.
  Optional input ablation is PROPOSED, not selected; ESTIMATE planned extra motion runs three
  (twelve total versus core nine), runtime/benefit UNKNOWN. Main route remains as confirmed.
- Updated ADR, Phase 2 discussion/requirements, progress/handoff/history/milestones/questions and
  constitution. No data/code/config/model/viewer change, training/test/video runtime, experiment,
  metric, human review, installation/download/upload/commit/push or external contact/sharing.
  Global registry unchanged; optional direct ablation is next, UI choice follows.
- Final readback PASS: scope references present, registry zero rows, proposal 06 absent, tracked
  implementation/shared/source-workbook diff empty; git diff --check exit 0 with existing
  line-ending warnings. No runtime or upload action performed.

## 2026-11-28 - Reviewer availability reported; private package scope discussion

- Owner answered A to actual availability: BdSL-competent reviewer available this week, recorded
  OWNER-REPORTED in ADR-0042. No completed review, rating or independent qualification check.
  Human/video review NOT_PERFORMED; existing workbook review fields unchanged.
- Seven shell documentation/source reads exited 0. Exact commands/results:
  [Phase 2 follow-up ledger](inspection_logs/2026-11-28_phase2_followups_commands.md), reviewer section.
- MEASURED code inspection: features/layout.py defines allowed keys and privacy_problems(); extract.py
  derives facial-expression/head-rotation features. No raw video/feature payload read, privacy check
  executed or future upload bundle audited. No claim of anonymity or completed package verification.
- Updated discussion/requirements, ADR/progress/current/history/milestones/questions/constitution.
  Next scope question: derived feature/text/metadata/code contents and owner-only versus approved
  team access or restrictions. Actual upload approval comes after a prepared file list/hash review.
- No reviewer contacted/data shared, implementation/data/config mutation, training/test/video runtime,
  model metric/experiment, install/download/upload/commit/push. Global registry unchanged.
- Two ledger-heading authoring patches failed without mutation (blank-line context, then hunk
  ordering). An additional ledger readback exited 0; corrected ordered patch succeeded. No source,
  data, review or runtime result was changed; final scope readback remains applicable.
- Final readback PASS: reviewer/pending-review/package boundaries present; registry zero rows,
  proposal 06 absent, tracked implementation/shared/source-workbook diff empty; git diff --check
  exit 0 with existing line-ending warnings. No actual human review or upload was performed.

## 2026-11-28 - Complete-sequence choice recorded

- Owner selected A/Recommended; ADR-0041 confirms complete sentence/gloss/video pairs, length-aware
  batching/padding/masks and smaller batches for long clips. No arbitrary cuts or silent truncation.
  Exact sizes/limits/accumulation and runtime fit still pending; no segmentation task selected.
- Six documentation-read shell invocations exited 0. Exact commands/results:
  [Phase 2 follow-up ledger](inspection_logs/2026-11-28_phase2_followups_commands.md).
- Updated ADR, discussion/requirements, progress/handoff/history/milestones/questions and constitution.
  Next question is actual BdSL versus Bangla-text reviewer availability; no reviewer or review result
  assumed. Missing review is not an inherited administrative prerequisite to other authorised work.
- No source data/code/config/viewer/model inspection or mutation, runtime/model test, experiment,
  new metric, installation/download/upload/commit/push. Global registry unchanged; no new model run.
- Final readback PASS: decision/next-topic references present, stale pending-length marker absent;
  registry zero rows, proposal 06 absent, tracked implementation/shared/source-workbook diff empty;
  git diff --check exit 0 with existing line-ending warnings. No runtime/human review was performed.

## 2026-11-28 - Avatar choice and saved-duration audit

- Owner chose rendering A; ADR-0040 records VRM avatar/common model settings, model labels, real
  reference and skeleton debug. No generated-human pipeline or length policy selected.
- Eight shell reads/aggregations exited 0. One functions JavaScript authoring call had a syntax error
  before any nested tools ran; corrected call succeeded. Exact commands/tool outcomes:
  [avatar/length ledger](inspection_logs/2026-11-28_avatar_length_commands.md).
- MEASURED saved manifest all rows: 5,010, duration min/median/max 1.300/6.3515/47.731s; over
  20/24/30s counts 24/10/2. Distinct stored-hash pool: 3,456, min/median/max 1.300/6.654/47.731s;
  corresponding counts 16/7/1. Raw videos/workbook not read, decoded, copied or rehashed.
- MEASURED source/config: 15fps features, base/k400 predicted-length caps 300/360 frames (=20/24s),
  training batches pad to actual length; historical cap-hit rate UNKNOWN. Full feature counts and
  GPU memory/runtime UNKNOWN. No benchmark or model/test evaluation was run.
- Checked official PyTorch batching/padding docs. Complete-sequence batching versus genuinely
  aligned segmentation is a proposal awaiting owner choice; no invented chunk labels or silent cuts.
  Corpus duration audit is not final-test model tuning; later length settings use train/validation only.
- Updated ADR, discussion/requirements, progress/current/history/milestones/questions, constitution,
  dataset work log and code map. No implementation/config/source-data changes; no experiment,
  model metric, installation/download/upload/commit/push. Global registry unchanged.
- Final readback PASS: avatar-choice/duration references and pending sequence boundary present;
  registry zero rows, proposal 06 absent, tracked implementation/shared/source-workbook diff empty;
  git diff --check exit 0 with existing documentation line-ending warnings. No runtime test executed.

## 2026-11-28 - Core family selection and rendering-topic inspection

- Owner accepted Recommended/A. ADR-0039 selects Model B + attention BiGRU + compact Progressive
  Transformer adaptation, B0/B1 additional; Model A separate. Required three seeds retained. No
  exact hyperparameters/budget caps, new training, model download or proposal 06 approval implied.
- Eleven documentation/source shell inspections exited 0. Initial mixed-object viewer search output
  hid match text; direct reads/explicit line output confirmed VRM loader, fixed viewer panels, camera/
  WebGL renderer and WebM MediaRecorder. Skeleton exporter uses mp4v. No viewer/render test ran.
- One apply_patch failed to match wrapped text; readback showed no partial change, corrected patch
  succeeded. This was an authoring error, not a failed data/model test.
- Read official VRM format and AnimateDiff repository/setup/limitations for the rendering question.
  No local paper PDF opened, model installed/downloaded or data sent. Extra generative integration/
  compute and sign-fidelity concerns are unmeasured engineering inferences, not a benchmark.
- Exact commands/tool outcomes: [selection/rendering ledger](inspection_logs/2026-11-28_model_selection_rendering_commands.md).
- Updated decisions, discussion/requirements, progress/current/history/milestones/questions and
  active README/constitution status. No dataset/source-code/config/test/viewer implementation changed.
  No experiment or model metric to register; next topic is intended avatar versus generated-human
  video appearance, with accepted avatar scope retained unless the owner changes it explicitly.
- Final readback PASS: ADR-0039 references present, stale pending model-choice marker absent,
  registry zero rows, proposal 06 absent, tracked implementation/source-workbook diff empty;
  git diff --check exit 0. Existing/current documentation line-ending warnings remain; no runtime test.

## 2026-11-28 - Quota snapshot and model-feasibility recommendation

- Owner reports free Kaggle GPU 30h available of 30h (ADR-0038); exact current GPU/VRAM/throughput
  UNKNOWN. Account snapshot is owner-reported, not independently queried. No model selection yet.
- Inspected current Model B, trainer, base config, saved k400 run/metric metadata and primary model
  documentation. Eleven shell invocations exited 0; two had nonterminating path errors, corrected:
  src/bdsl/train_gloss2motion.py -> src/bdsl/models/train_gloss2motion.py; configs/base -> configs/base.yaml.
- Exact commands, web queries/pages and outcomes:
  [quota/model ledger](inspection_logs/2026-11-28_quota_model_recommendation_commands.md).
- MEASURED code: existing NAR Model B, CUDA/device plumbing, checkpoint/resume and masked
  position/velocity/duration losses. HISTORICAL MEASURED k400 gloss run training counters by seed
  42/43/44: 98.7/87.3/77.9 s. These are not a current benchmark, full notebook cost or full-data forecast.
- Primary sources checked: official PyTorch attention/GRU tutorial, Saunders arXiv abstract/author
  repository/dependency list, official BanglaBERT repository/small model card, and Kaggle docs.
  Direct Kaggle docs returned no readable lines; official-domain search supplied session-cap text.
  No third-party timing/quota assertions used; no paper PDFs in research/papers/ opened.
- Updated Phase 2 record with PROPOSED core three learned families (Model B, attention BiGRU,
  compact Progressive Transformer adaptation), four-model frozen-BanglaBERT alternative, fair-input
  comparison and ESTIMATE quota caps. Full-data timing/quality and feature readiness UNKNOWN.
- This is discussion evidence only: no code/data changes, new model run, benchmark, model metric,
  installation, model/data download, upload, commit or push. Global experiment registry unchanged.
  Model-family choice remains the owner's next question, not an accepted design ADR.
- Final readback PASS: ADR-0038 and proposal boundaries present; global registry zero rows;
  proposal 06 absent; tracked implementation/source-workbook diff empty; git diff --check exit 0
  with twelve existing LF-to-CRLF warnings. No runtime benchmark or new model score was run.

## 2026-11-28 - One-week available-time constraint and tracking

- Owner answered "1 week"; ADR-0037 records the confirmed available window. ESTIMATE calendar
  endpoint around 2026-12-05; exact institutional cutoff UNKNOWN. No guarantee that the requested
  full comparison fits without current compute evidence and later benchmarks.
- Read-only orientation: six shell invocations exited 0. Exact commands/results:
  [deadline-window ledger](inspection_logs/2026-11-28_deadline_window_commands.md).
- Updated ADR, Phase 2 discussion/requirements, progress/handoff/history/milestones and questions.
  Next topic is current Kaggle GPU options/remaining quota; historical October values stay historical.
- No source-data inspection/change, model/code change, training, evaluation, installation, download,
  upload, commit or push. No new experiment to register; global registry unchanged.
- Final readback: documentation references PASS, registry zero rows, git diff --check exit 0;
  twelve existing line-ending warnings remain. No new technical failure in this step.

## 2026-11-28 - Model-count scope decision and tracking

- Owner accepted the specific count recommendation: existing Model B is included in the requested
  three/four learned motion models; B0/B1 are additional baselines (ADR-0036). Final families/count
  are not selected. Next question: G6 actual deadline, then current Kaggle constraints.
- Read-only documentation orientation: six shell invocations exited 0; no runtime/model test,
  experiment, source-data inspection, installation, download, upload, commit or push.
- Exact commands/results: [model-count ledger](inspection_logs/2026-11-28_model_count_scope_commands.md).
- Updated discussion/requirements, ADR, progress/handoff/history/milestones and open questions.
  Global experiment registry unchanged; no new experiment exists to register. Deadline/quota UNKNOWN.
- Final readback: ADR-0036 references present in decision/plan/progress/current/questions; global
  registry zero rows; git diff --check exit 0 with twelve existing line-ending warnings. No new failure.

## 2026-11-28 - Synthetic paired dataset, draft split and saved-file verification

- Scope: owner explicitly requested paired-data generation during Phase 2. Latest no-blank/near-copy
  instructions govern (ADR-0035). No model implementation/training or proposal 06 was authorised.
- Exact command ledger: [paired-dataset commands](inspection_logs/2026-11-28_paired_dataset_commands.md).
  Builder/verifier inputs and artifacts are in ignored work/paired_dataset/. No new model run rows.
- Setup: existing Node v24.13.0 and bundled @oai/artifact-tool; existing .NET ZIP/XML and PowerShell CSV
  tooling. Managed dependency and node-repl tools failed; .venv Python trampoline failed with permission
  denied. No package installation/download; fallback runtime succeeded. Process inspection via CIM
  was denied (nonterminating diagnostic). A nested-template authoring call had a JS syntax error before
  writing any file; corrected authoring succeeded.
- Generation: assistant-authored conservative grammar templates plus 348 individual entries, not an
  external API call for each gloss. Retained ambiguous tense/context rather than inferring meaning.
  Independent human, expert or video review NOT_PERFORMED. Exact serving-model revision UNKNOWN.
- MEASURED final data: 5,010 rows and unique Index values; 3,414 exact gloss strings; 3,378 normalized
  glosses; expanded 1,548 rows/1,261 unique; same_as_gloss 3,462 rows/2,117 unique; zero blanks.
  Review sample: 100 deterministic random unique glosses, 50 per type; reviewer fields empty.
  Full same-as-gloss list covers all 3,462 rows using Related_Indices.
- MEASURED draft split: train 4,051 (1,239 expanded + 2,812 same); val 583 (190 + 393);
  test 376 (119 + 257). Known leakage blocks: 3,339. Independent checks found no crossing by
  normalized gloss, identical synthetic input, stored video hash, original known group or block.
  Prior k400/pilot/sample exposure excluded from new proposed test. Unknown shared segments/signers
  remain limitations. Existing S1/test lock untouched; no new model test score computed.
- Independent failure and correction: first saved-XLSX/CSV comparison failed at row 1 because
  PowerShell CSV import trimmed unquoted leading whitespace. Original XLSX gloss had been preserved.
  Updated derived CSV writer to quote leading/trailing whitespace; rebuilt; complete independent
  saved-file verification exited 0/PASS. Output: work/paired_dataset/verification_report.json.
- Source workbook SHA-256 unchanged:
  15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
  Final paired XLSX SHA-256:
  5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15.
  Historical test-lock SHA-256 unchanged:
  7a099550782599786bce0c035b89f30a729027835addcaf8c60c4e21df81168e.
- All five workbook sheets rendered and visually inspected. Main-sheet Bangla/header/columns readable;
  review lists, split/type counts and synthetic provenance visible. No full-video payload was decoded
  or rehashed. WER/BLEU/chrF NOT_RUN, not fabricated zeros. Overall and per-type synthetic scores
  required in later evaluation; low copy error is not evidence of linguistic BdSL correctness.
- Documentation: ADR-0035, Phase 2 discussion plan, progress/current handoff/history/milestones,
  questions, rules and dataset/codebase notes updated. No trainer/config/model/test/viewer edits.
- Final scope/hash check: 14 artifact-manifest entries rehashed PASS; all derived data/registry paths
  checked are ignored; global model registry zero rows; proposal 06 absent; tracked src/config/test/
  viewer/version/shared/source-workbook diff empty. git diff --check exited 0 with twelve existing
  LF-to-CRLF warnings. No persistent Git configuration or .gitattributes change was made.

## 2026-11-28 - Phase 2 topic 1 orientation/tracking
- Owner authorised Phase 2 discussion only. Read protocol, current handoff, history, milestones,
  root instructions, PROGRESS/requirements and G24; all five shell invocations exited 0.
- Exact commands/results: [topic 1 ledger](inspection_logs/2026-11-28_phase2_topic1_commands.md).
- No new dataset measurement or runtime test. Existing workbook evidence is from Phase 0.
  Distinct paired natural-language input availability remains UNKNOWN; real-gloss source remains
  owner-confirmed. No new design ADR or registry experiment row.
- Verification invocation 6: active Phase 2/topic-pending/G24-OPEN readback passed; registry zero rows;
  proposal 06 absent; git diff --check exit 0 with twelve existing line-ending warnings.

## 2026-11-28 - Phase 1 fix-first source assessment
- Scope: Owner-authorised assessment only. Exact commands/results:
  [Phase 1 command ledger](inspection_logs/2026-11-28_phase1_commands.md). No embedded doc commands,
  Python, pytest, training, extraction or inference were executed.
- MEASURED code: training/demo use G0/reviewed/text paths rather than the new real-gloss adapter.
  Extraction is pilot-only; trainer parser choices are pilot50/kaggle400.
- MEASURED length behavior: generate clamps inference to max_frames (base 300/k400 360), equal to
  20/24 seconds at configured 15 fps (DERIVED). Training batches use true lengths; no training
  truncation inferred. Token positions have fixed capacity 32. Affected item count UNKNOWN.
- MEASURED B1 edge: b1_pool can fall back to different-index/all train clips after filtering every
  unrelated item. Hash/shared-segment exclusions can be undone. Historical activation/score impact
  UNKNOWN; no observed historical leakage is claimed and no runtime test was executed.
- MEASURED existing loss: velocity/length terms exist; _val_loss monitors position L1 only.
  Damping scores are historical evidence, not new evaluation.
- MEASURED package/integrity: old raw-video package excludes .npz; Setup.finish hashes STATE.json
  before _mark("finished") changes it. Global per-seed and existing version registry schemas differ.
- MEASURED settings/saved provenance: core.autocrlf=true, .gitattributes absent; three main k400
  runs record dirty=false, cuda:0, seeds 42/43/44, package commit 933e9032ac3a3664e447c4e658a335f0ed621ffa.
- Documentation write attempt: whole-current_task apply_patch failed to match historical text;
  targeted ASCII-context updates were used instead. No source/runtime failure is inferred.
- Assessment written; fixes/times remain proposals/estimates, no new experiment or design decision.
- Final readback: thirteen fix sections, current Phase 2 handoff/progress, zero proposal-06 files,
  global registry zero rows/ignored and old k400 registry ten rows; no tracked implementation edits.
  A temporary per-command core.autocrlf=false whitespace check failed on CRLF (Git exit 2).
  Recheck with existing repo configuration passed git diff --check (exit 0), with twelve existing
  line-ending warnings; new assessment/ledger files have zero trailing-whitespace matches.
  Exact failed/corrected scripts are ledger invocations 12/13. No persistent Git config change.

## 2026-11-28 - Phase 0 inspection and owner-policy documentation
- Scope: Read-only source/artifact inspection plus expressly requested rules/tracking updates.
  Exact shell scripts and actual exit results: [command ledger](inspection_logs/2026-11-28_phase0_commands.md).
  Every shell invocation from this Phase 0 step is listed there; no embedded proposed command was executed.
- MEASURED workbook/filenames: Names, Index and a blank third header; 5,010 data rows/unique indices,
  zero empty Names; 5,010 MP4 files, 71,206,505,652 bytes, zero missing/extra IDs.
  Workbook SHA-256 before/after: 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
  Filename/size inspection only; no video decoding or full-video rehash in this step.
- MEASURED saved indexes: 3,456 distinct stored video hashes, 3,378 normalized sentences; declared
  duration min/median/max 1.300/6.3515/47.731 s. Manifest SHA-256 2ff133cf6bb2ec33f544133cd424594465b531a83ab8554cd498d099a0588d82;
  S1_v0 CSV SHA-256 40481a5faedc962a0ad92d5f7ec515c36aa34a46bf6d6127db77d81009c76cc0;
  both match their saved metadata.
- MEASURED artifacts: 50 pilot VIDEO feature files, 400 k400 split-folder feature files, seven pilot
  notebook files and ten k400 notebooks parsed as JSON. Existing k400 registry: ten rows.
  Three main k400 run.json files record seeds 42/43/44, cuda:0, clean package provenance
  at commit 933e9032ac3a3664e447c4e658a335f0ed621ffa. These are saved results, not new training.
- MEASURED source/config: core.autocrlf=true; .gitattributes absent. Full extractor refuses non-pilot50;
  trainers choose pilot50/kaggle400. Current demo uses G0 then Model B; Model A is not called.
  B1 uses token Jaccard, not semantic retrieval. Skeleton writer uses mp4v.
  New source designation and inherited-blocker policy are not yet implemented in executable guards.
- Historical evidence read: k400 coordinate gains coexist with velocity 0.14 and hand-energy 0.03
  (gloss model); its final test is already consumed. Last reported full pytest: owner PC 238 passed
  before cleanup. Current full-suite result UNKNOWN; no test was run in this inspection.
- Inspection errors: querying processed/features/fa89892d4908 gave a nonterminating missing-path error
  and a misleading intermediate count zero; follow-up established 400 files under train/val/test.
  configs/model also did not exist; follow-up established configs/base.yaml, data/ and env/.
  Both failures are retained in the command ledger; neither indicates absent model checkpoints/features.
- Policy changes are owner requirements, not scientific measurements or evidence of expert validation.
  No historical G0/mock rows, scores, checkpoints, final-test lock or source data were edited.
- Final verification command is invocation 23 in the linked ledger: required files/amendments present;
  three new ADR headers; global registry zero rows and ignored, old k400 registry ten rows; no
  proposal 06; workbook hash unchanged; tracked edits limited to documentation. git diff --check
  reported no whitespace errors; existing LF-to-CRLF warnings observed. No runtime test was run.

## What we care about (per area)
Evaluation protocol: ADR-0020 (metric set accepted in principle). Pilot results are "pipeline tests";
reported numbers need the S1 test set, 3 seeds and confidence intervals.

## Planned test cases
Acceptance tests per step are listed in `milestone_log.md` (milestones 5–10) and `current_task.md`.
Results are logged here only after they are actually run.

---

## 2026-10-23 — kaggle400 run-1 local commit on the desktop (measured)
- Setup: owner's desktop, PowerShell commit block from the chat: `uv run pytest -q`; then, only on success,
  `git add` of the listed paths (`kaggle/outputs`, `kaggle/processed/qc`, notebook 07, `build_notebooks.py`,
  `tests/test_k400_misc.py`, `agent_docs`, `DATASET_WORK_LOG.md`, `.gitignore`); a filter on the staged names
  (`.pt/.pth/.ckpt/.npz/.mp4/.zip`, `motion_real`, `motion_B1`, `mediapipe_route`, `kaggle.json`) that unstages
  everything and stops if any match; commit with `kaggle/work/commit_message_run1.txt`.
- Result: **210 passed in 50.27 s**; filter: nothing matched; **162 files** committed as **`b705768`**
  ("kaggle400 run 1: Kaggle results, notebook-07 safety stop, notes"); `git log`: `b705768` → `933e903` →
  `acb711c` (origin/main); `git status --short` empty. **Not pushed.**
- Notes: Git warned "LF will be replaced by CRLF" for every new text file (`core.autocrlf=true`, G12) —
  expected. The run-1 report (Claude Doc, 2026-10-23) takes its numbers from the entries below; the output
  folders it names (`kaggle/outputs/eval/`, `tables/`, `figures/`, `avatar/<5 clips>/`, `FINAL_TEST_LOCK.json`)
  were confirmed on the desktop by a folder listing.

## 2026-10-23 — kaggle400 run-1 small results copied into the project + privacy scan (measured)
- robocopy `…/run1/k400/outputs` → `kaggle/outputs` excluding `*.pt *.npz *.mp4 motion_real.json motion_B1.json`:
  2,031 files seen, **144 copied (4.25 MB)**, 1,887 skipped, 0 failed (6 "extras" = existing README/.gitkeep);
  `…/processed/qc` → `kaggle/processed/qc`: 4 files (139.8 kB); `OUTPUT_HASHES.csv` → `OUTPUT_HASHES_run1.csv`.
- AI check of every copied file (listing + content scan of all 141 text files in the workspace): no `.pt`,
  `.npz`, `.mp4`, `motion_real.json` or `motion_B1.json`; largest file 0.35 MB. Personal markers: only
  `kaggle/outputs/env/mediapipe_route.json` contains the owner's Kaggle username (one path) → kept out of
  Git (owner). No e-mail, Windows user path, PC name, API key or password; "token" hits are package names
  (`tokenizers`, `tiktoken`); `registry.csv` has generic `/kaggle/working/k400/...` paths only.
- Added by hand: `kaggle/outputs/RUN1_NOTES.md` (provenance, failed first attempt of 07, main results,
  limitations, what is and is not in Git); `kaggle/outputs/README.md` header updated.

## 2026-10-23 — kaggle400 outputs downloaded to the desktop and checked (measured)
- Download: Kaggle offers no "download all outputs" button (only Kaggle CLI with an API key, or the .ipynb).
  A helper notebook `10_pack_outputs` (input = output of 09; copies files into one zip, computes nothing)
  packed `/kaggle/input/notebooks/<owner>/09-avatar-export/k400`: **2,449 files, 874.6 MB**
  (`k400_outputs_run1.zip`). The owner downloaded it and extracted it to
  `kaggle/work/downloads/run1/k400/` (gitignored).
- `k400_run.py verify-download`: **2,447/2,448 files match `OUTPUT_HASHES.csv`**, MISMATCH `STATE.json` →
  "DOWNLOAD CHECK: FAIL". Cause (code + file check in the workspace): `Setup.finish()` writes
  `OUTPUT_HASHES.csv` and then appends a "finished" entry to `STATE.json`. Removing only that last entry
  ("09_avatar_export finished", 15:33:49 UTC) and writing the JSON the same way reproduces the listed hash
  exactly (`759f3cbf…`, 2,869 bytes). → **All 2,448 files arrived byte-identical**; the check fails by design
  flaw for STATE.json in every run (G18 item 8).
- Owner: the files are there and the skeleton videos play on the desktop. (The AI could not fetch the videos:
  8 folders deep, the desktop link allows 7.)
- AI check of the report files (read in the workspace): FINAL_TEST_LOCK created 20261023T151119Z, results
  `FINAL_test_20261023T151119Z`, override none, history empty, code = package `933e903…`, dirty False;
  frozen runs = the three runs of notebooks 04/05/06, for_paper true. Figures F2, F4, F5 (test), F6 (test)
  viewed: rendered correctly, labels and CIs present.
- TEST numbers not printed by notebook 07 (from T4_modelB_test, mean ± sd over 3 seeds [95% CI]): Model B
  gloss velocity ratio **0.14** [0.12, 0.16], jerk ratio 0.11, **hand-energy ratio 0.03** [0.02, 0.05],
  diversity 0.43; Model B text velocity 0.18 [0.16, 0.21], jerk 0.15, hand energy 0.05 [0.04, 0.06],
  diversity 0.50; B0 velocity 0.11, hand energy 0.02, diversity 0.00; B1 velocity 1.13, hand energy 1.61,
  diversity 1.00. Duration error (s): gloss 1.92, text 1.66, B0 2.05, B1 1.97.
- T5 paired (test): Model B (gloss and text) lower than B0 and than B1 on every MPJPE and DTW-MJE metric
  (body, left hand, right hand; CIs exclude 0; e.g. gloss − B0 MPJPE body −0.013 [−0.019, −0.006]);
  duration error vs B0/B1 not distinguishable; gloss − text: no position/DTW difference, duration error
  gloss higher by 0.26 s [0.01, 0.51].
- T3: Model A best epochs 62 / 92 / 57 (seeds 42 / 43 / 44), val WER at best 31.4 / 32.0 / 31.4.
  F2 (Model B gloss): train position L1 falls 0.70 → 0.33 while val L1 stays ≈ 0.63–0.66 after
  ~15–40 epochs → strong over-fitting; little generalisation beyond an average pose per sentence.
- Hand coverage (MediaPipe detections, all 400 clips): left 63.3%, right 25.3% of frames (RESULTS_SUMMARY).

## 2026-10-23 — kaggle400 Step D, notebook 09 (avatar export, 5 TEST sentences) on Kaggle — PASS, videos not browser-playable
- Setup: `09_avatar_export` (Save & Run All), inputs = dataset `bdsl-k400` + output of `08_report_figures`
  ("carried over: 2413 files"), Accelerator None, Internet On; reported by the owner 21:43 UTC+6.
- Exported (index → B1 source clip): 1255 → 787 ("তুমি কি সি পি কিভাবে"), 2513 → 2492, 1863 → 1663, 3061 → 3062,
  3232 → 3098; each folder has motion_modelB/B1/real.json, demo_log.json, info.json, LIMITATIONS.md and
  `skeleton_modelB_B1_real.mp4` (about 1.6 MB). Nothing re-scored.
- Output: 2,448 files (873.7 MB) with `OUTPUT_HASHES.csv`. Final list: PASS avatar export done · PASS 5 skeleton
  videos → **NOTEBOOK RESULT: PASS**.
- Problem (owner): the skeleton video does not play in Kaggle's browser player (stays at 0:00). Cause
  (workspace check): `src/bdsl/avatar/export.py` writes with OpenCV fourcc `mp4v` = MPEG-4 Part 2 (smoke-test
  file: codec mpeg4, 1440 × 570, 15 fps, 180 frames), which browsers do not decode. The files are expected to
  play in a desktop player (e.g. VLC) — to be checked after download → G18 item (7).
- **Step D complete: notebooks 00–09 all PASS** (07 on its second attempt, see below).

## 2026-10-23 — kaggle400 Step D, notebook 08 (tables, figures, RESULTS_SUMMARY.md) on Kaggle — PASS (measured)
- Setup: `08_report_figures` (Save & Run All), inputs = dataset `bdsl-k400` + output of `07_baselines_eval`
  Version 2 ("carried over: 2363 files"), Accelerator None; reported by the owner 21:27 UTC+6.
- `k400_run.py report`: tables T1_split, T2_feature_coverage, T3_training, T8_train_val_test,
  T4_modelB_{val,test}, T5_paired_{val,test}, T6_modelA_{val,test}, T7_error_analysis_{val,test} (12);
  figures F1_split_summary, F2_curves_modelB_gloss, F3_curves_modelB_text, F4_curves_modelA,
  F5_methods_{val,test}, F6_error_analysis_{val,test} (8); **missing: none**; **185 numbers** in the results
  ledger; `final_test_done: true`.
- Output: 2,412 files (863.1 MB) with `OUTPUT_HASHES.csv`. Final list: PASS report built · PASS final test
  results present → **NOTEBOOK RESULT: PASS**.
- Not yet checked: the tables' contents (incl. TEST velocity/diversity) and the figures by eye — after the
  outputs are downloaded to the desktop. `RESULTS_SUMMARY.md` is generated from saved files and does not
  mention the crashed Version 1 of notebook 07; that note must be added in the write-up.

## 2026-10-23 — kaggle400 Step D, notebook 07 Version 2 (freeze + VAL + the final TEST) — PASS (measured)
- Setup: `07_baselines_eval` Version 2 ("run 2", Save & Run All) with the updated notebook (cell 2 safety stop),
  inputs = dataset `bdsl-k400` + output of `06_train_model_a`, Accelerator None (evaluation on CPU), Internet
  On; reported by the owner 21:15 UTC+6. This is the second attempt; Version 1 crashed before producing any
  result (entry below) — to be reported openly (owner decision, option a).
- `pip install sacrebleu==2.6.0`: exit 0 → "sacrebleu OK". `list-runs` → `freeze`: the same three runs as in
  Version 1 — model_b_gloss `gloss2motion_gloss_kaggle400_20261023T135437Z`, model_b_text
  `gloss2motion_text_kaggle400_20261023T141059Z`, model_a `G0REF_text2gloss_kaggle400_20261023T142908Z`;
  for_paper true; split lock sha256 `529d82c2…`. `evaluate --split val`: done (output not copied here).
- `evaluate --final` (test split, read for the first time to produce a result): results
  `outputs/eval/FINAL_test_20261023T151119Z/`; **`FINAL_TEST_LOCK.json` written** (created 20261023T151119Z).
- **TEST results** (40 clips; measured; small-scale, signer-dependent; body in shoulder widths, hands in mm;
  Model B = mean over seeds 42/43/44):
  | method | MPJPE body | DTW body | MPJPE left hand | MPJPE right hand |
  |---|---|---|---|---|
  | Model B, G0 gloss input | 0.199 | 0.181 | 49.5 | 57.3 |
  | Model B, Bangla word input (ablation T) | 0.198 | 0.181 | 48.5 | 56.5 |
  | B0 mean motion | 0.212 | 0.199 | 53.3 | 63.2 |
  | B1 retrieval | 0.249 | 0.198 | 61.6 | 64.9 |
  (unrounded body MPJPE: gloss 0.19944, text 0.19817, B0 0.21237, B1 0.24880)
- Paired differences, DTW body, bootstrap 95% CI over test items (1,000 resamples): gloss − B0 **−0.017
  [−0.025, −0.009]** (excludes 0); gloss − B1 **−0.017 [−0.032, −0.004]** (excludes 0); text − B0 **−0.017
  [−0.025, −0.009]** (excludes 0); gloss − text **−0.000 [−0.005, +0.005]** (does not exclude 0).
- Model A on TEST (agreement with the rule glosser, G0 pseudo-gloss — not BdSL correctness), mean of 3 seeds:
  WER **19.7** (sd 1.0), exact match 54.2%, tag accuracy 94.2%, BLEU 68.7, chrF 76.8. (Test OOV 12.1% vs
  val 20.7% of word tokens — notebook 03 / SPLIT_REPORT.)
- Reading (AI, evidence only): on these 40 test clips both Model B variants have a small but CI-supported
  lower DTW body error than B0 and B1 (≈ 8% vs B0); gloss input and word input do not differ. Velocity and
  diversity on TEST are not in this printout (notebook 08 tables); on VAL Model B moved at 13–18% of real
  speed, which must be reported next to the error numbers. Low coordinate error is not proof of correct BdSL.
- Output: 2,362 files (861.8 MB) with `OUTPUT_HASHES.csv`. Final list: PASS configuration frozen before the
  test · PASS VAL evaluation done · PASS final TEST evaluation done once, lock written → **NOTEBOOK RESULT: PASS**.
- Never re-run notebook 07 (G15).

## 2026-10-23 — kaggle400 Step D, notebook 07 Version 1 (freeze + VAL + final TEST) — ERROR, no result produced
- Setup: `07_baselines_eval` Version 1 (Save & Run All), inputs = dataset `bdsl-k400` + output of
  `06_train_model_a` ("carried over: 1949 files"), Accelerator None; full log from the owner, 20:52 UTC+6.
- `pip install sacrebleu==2.6.0` failed: 5 retries, "Failed to resolve 'pypi.org' (Temporary failure in name
  resolution)" → no Internet in this version (cause of the missing Internet not yet confirmed). The notebook did
  not stop there (the pip exit code was not checked — design flaw, G18 item 5).
- `list-runs` + `freeze`: OK. Frozen (for_paper true; split lock sha256 `529d82c2…`): model_b_gloss
  `gloss2motion_gloss_kaggle400_20261023T135437Z` (notebook 04), model_b_text
  `gloss2motion_text_kaggle400_20261023T141059Z` (05), model_a `G0REF_text2gloss_kaggle400_20261023T142908Z` (06).
  No NFP_, DRYRUN_ or overfit run was frozen.
- `evaluate --split val`: crashed in `evaluate_text` (`ModuleNotFoundError: sacrebleu`); nothing written.
- `evaluate --final`: crashed at the same place. **Code check (workspace, `kaggle400_eval.evaluate`):** inside
  the test-access block the code had already loaded the test split and computed the Model B / B0 / B1 test
  errors in memory (`evaluate_motion`) and Model A test outputs, then crashed at the first BLEU/chrF call.
  Nothing is printed or written before that point: **no test number was produced, saved or seen**, and
  `FINAL_TEST_LOCK.json` was not written. The next cell failed with FileNotFoundError (no lock) → version Error.
- Owner decision (chat, 20:57 UTC+6): option (a) — run notebook 07 once more with the same frozen runs and
  report this failed first attempt openly (test log and paper). Safety stop added before the re-run: cell 2 of
  `kaggle/notebooks/07_baselines_eval.ipynb` (and `kaggle/tools/build_notebooks.py`) now asserts that
  `sacrebleu` is installed and importable before the freeze and before any test access; new test
  `test_notebook_07_stops_before_freeze_and_test_when_sacrebleu_is_missing`; workspace suite **210 passed**.
  The uploaded `code/` (commit `933e903`) is unchanged, so the runs keep their clean-code status.

## 2026-10-23 — kaggle400 Step D, notebook 06 (Model A on G0 references) on Kaggle — PASS (measured)
- Label (printed by the run): "agreement with the rule glosser (G0 pseudo-gloss); references are G0 auto_draft
  outputs, not BdSL annotation; says nothing about BdSL correctness".
- Setup: notebook `06_train_model_a` Version 1 (Save & Run All, GPU T4 x2; `cuda:0`), inputs = dataset
  `bdsl-k400` + output of `05_train_ablation_text`, Internet On (sacrebleu 2.6.0); reported by the owner
  20:37 UTC+6. A-GRU 2,082,968 parameters; vocab src 420 / tgt 408; train 320 / val 40.
- Dry run (`DRYRUN_G0REF_…`): 1 step per seed on `cuda:0`, train loss 6.043 / 6.038 / 6.136, finite.
- Overfit checks (engineering, never results): 1 sentence → WER 0.0, exact 100% at epoch 2; 40 sentences →
  WER 0.0, exact 100% at epoch 13 (tags 100%, BLEU 100, chrF 100). The code can learn.
- Real run (for the paper, clean code; 3 seeds, early stopping on VAL WER vs G0), mean of 3 seeds:
  train WER 0.0, exact 99.9%, tags 100%, BLEU 100.0, chrF 100.0; **val WER 34.5%, exact match 30.0%,
  tag accuracy 97.5%, BLEU 47.0, chrF 60.6**. (Per-seed best epochs not copied into this log.)
- Reading (AI, evidence only): the train/val gap fits the vocabulary limit — 20.7% of val word tokens are
  unseen in train and become `<unk>` (notebook 03). These scores measure agreement with the G0 rule only.
- Output: 1,948 files (824.4 MB) with `OUTPUT_HASHES.csv`. Final list: PASS 3 seeds finished · PASS marked
  for the paper · PASS labelled as agreement with G0, not BdSL → **NOTEBOOK RESULT: PASS**.

## 2026-10-23 — kaggle400 Step D, notebook 05 (ablation T, Bangla words → motion) on Kaggle — PASS (measured)
- Setup: notebook `05_train_ablation_text` Version 1 (Save & Run All, GPU T4 x2; `cuda:0`), inputs = dataset
  `bdsl-k400` + output of `04_train_model_b`; reported by the owner 20:21 UTC+6. Same model and settings as
  notebook 04, input = normalised Bangla words (vocab 420; 2,724,881 parameters).
- Dry run (`DRYRUN_…`): 1 step per seed on `cuda:0`, train loss 1.589 / 1.484 / 1.508, val pos L1 0.816 /
  0.822 / 0.819; all finite.
- Real run (for the paper, clean code): seeds 42 / 43 / 44 → best epoch **66 / 34 / 38**, epochs run 126 / 94 / 98,
  training time 130.5 / 96.9 / 101.3 s.
- Measured on **VAL** (40 clips; no CIs here): Model B (text, mean of 3 seeds) MPJPE body **0.216**, left hand
  **52.4 mm**, right hand **62.3 mm**, velocity ratio **0.177**, diversity ratio **0.464** (B0 and B1 as in
  notebook 04: 0.229 / 56.8 / 63.4 and 0.265 / 66.2 / 67.4). Train: 0.168 / 34.8 / 39.6 mm, velocity 0.173,
  diversity 0.554.
- Reading (AI, evidence only): on VAL, word input ≈ G0-gloss input (notebook 04: 0.218 / 52.1 / 61.6 mm) in
  position error, with somewhat more motion (velocity 0.18 vs 0.13); G0 glosses show no measurable advantage
  here. The TEST comparison with 95% CIs and paired differences comes from notebook 07.
- Output: 1,915 files (670.6 MB) with `OUTPUT_HASHES.csv`. Final list: PASS dry run on cuda · PASS loss
  finite · PASS 3 seeds finished · PASS marked for the paper → **NOTEBOOK RESULT: PASS**.

## 2026-10-23 — kaggle400 Step D, notebook 04 (Model B, G0 gloss → motion) on Kaggle — PASS (measured)
- Setup: notebook `04_train_model_b` Version 1 (Save & Run All, GPU T4 x2; training on `cuda:0`), inputs =
  dataset `bdsl-k400` + output of `03_gloss_g0`; Python 3.13.15; reported by the owner 20:04 UTC+6.
  Model B 2,722,577 parameters, vocab 408, train 320 / val 40 clips; config = ADR-0026 + `max_frames` 360
  (proposed ADR-0028).
- Dry run (`DRYRUN_…`, never a result): 1 optimiser step per seed on `cuda:0`; train loss 1.588 / 1.462 /
  1.548, val pos L1 0.834 / 0.809 / 0.826 (seeds 42 / 43 / 44); all finite.
- Resume test (`NFP_…`, not for the paper; seed 42, 4 epochs straight vs 2 + resume 2): identical epoch-4 losses
  (train 0.8315, val pos L1 0.6855) and **max |weight difference| 0.0** on the GPU.
- Real run (for the paper, clean code `933e903`): seeds 42 / 43 / 44 → best epoch **38 / 27 / 18**, epochs run
  98 / 87 / 78 (early stopping on VAL masked position L1, patience 60), training time 98.7 / 87.3 / 77.9 s.
- Measured on **VAL** (40 clips; model checking only, not the paper's test result; no CIs here):
  Model B (mean of 3 seeds) MPJPE body **0.218** shoulder widths, left hand **52.1 mm**, right hand **61.6 mm**,
  velocity ratio **0.130**, diversity ratio **0.376**; B0 (mean motion) 0.229 / 56.8 / 63.4 mm, velocity 0.105,
  diversity 0.000; B1 (retrieval) 0.265 / 66.2 / 67.4 mm, velocity 0.981, diversity 0.941.
  Train (same metrics): Model B 0.187 / 42.3 / 47.7 mm, velocity 0.125, diversity 0.443; B0 0.218 / 53.7 / 62.5;
  B1 0.257 / 61.7 / 67.7.
- Reading (AI, evidence only): on val Model B has slightly lower position error than B0 and B1, but its motion
  is strongly damped (13% of the real velocity; diversity 0.38) — the same pattern as the pilot (G11). Whether
  the difference to B0 holds on TEST, with 95% CIs, is decided in notebook 07.
- Output: 1,536 files (470.3 MB) with `OUTPUT_HASHES.csv`. Final list: PASS dry run on cuda · PASS dry-run loss
  finite · PASS 3 seeds finished · PASS marked for the paper (clean code) · PASS resume reproduces the weights →
  **NOTEBOOK RESULT: PASS**.

## 2026-10-23 — kaggle400 Step D, notebook 03 (G0 pseudo-glosses + vocabularies) on Kaggle — PASS (measured)
- Setup: notebook `03_gloss_g0` (Save & Run All), inputs = dataset `bdsl-k400` + output of `02_extract_features`
  Version 1 ("carried over: 410 files from earlier notebooks (1 attached output)"), Accelerator None,
  Python 3.13.15; reported by the owner 19:45 UTC+6.
- G0 v0.1 drafts (rule-based pseudo-glosses, status auto_draft — NOT BdSL annotation): train 320 rows
  (tokens per rule R0 267, R1 20, R2 9, R2b 9, R3 5, R4 2, R5 26, R6 1,026), val 40 (R0 36, R1 2, R2b 2,
  R3 1, R5 1, R6 127), test 40 (R0 38, R1 2, R2 1, R2b 2, R5 5, R6 125); all `auto_draft`.
- `compare_with_committed`: **IDENTICAL** for train, val and test. Canonical SHA-256 on Kaggle = the committed
  desktop files (checked in the workspace): train `aa36b9a4…`, val `a77cf8bd…`, test `9960a5b8…`.
- Vocabularies (TRAIN only; = the committed `vocab_report.json`): Model B gloss input / Model A target G0
  408 types, val OOV 34/173 tokens = **19.65%**; Model B text input / Model A source 420 types, val OOV
  35/169 = **20.71%**.
- Output: 418 files (65.7 MB) with `OUTPUT_HASHES.csv`. Final list: PASS G0 files identical · PASS
  320 + 40 + 40 rows, all auto_draft → **NOTEBOOK RESULT: PASS**.

## 2026-10-23 — kaggle400 Step D, notebook 02 (MediaPipe extraction) on Kaggle — PASS (measured)
- Setup: notebook `02_extract_features` Version 1 (Save & Run All, started 18:18 UTC+6), input = dataset
  `bdsl-k400` only, Accelerator None (CPU), Internet On; Python 3.13.15; MediaPipe 0.10.35 via the main
  route into `/usr/bin/python3` (numpy 2.1.3, cv2 5.0.0); model SHA-256 `e2dab611…50c3f8` OK; 4 worker
  processes; time budget 300 min. Log reported by the owner 19:30 UTC+6. (An extra interactive draft run of the
  same notebook was also started by mistake and stopped; it is not used.)
- Result: **400/400 clips with features** (train 320/320, val 40/40, test 40/40); failures or missing **0**;
  privacy OK True; rotation OK True; max |frames − duration × 15| = 1; **feat_ver `fa89892d4908`** (= the
  pilot's VIDEO-mode features: same MediaPipe, model and settings).
- Time: 400 clips in **3,408.1 s (56.8 min)**, 8.5 s per clip with 4 workers on Kaggle CPU; not stopped by the
  time budget. 2,812 MediaPipe/TFLite log lines hidden by the filter.
- Output: 409 files (65.5 MB) under `/kaggle/working/k400` with `OUTPUT_HASHES.csv`.
- Final list: PASS all 400 clips · PASS no failures · PASS privacy · PASS rotation · PASS feat_ver = pilot →
  **NOTEBOOK RESULT: PASS**. Hand-coverage table not yet copied into this log.
- Observed: the extraction progress lines (every 20 clips) only appeared in the Kaggle log at the end
  (3468.7 s), because the child process's output was buffered → G18 item (4).

## 2026-10-23 — kaggle400 Step D, notebook 01 (upload + split check) on Kaggle — PASS (measured)
- Setup: notebook `01_data_split_check`, input = PRIVATE dataset `bdsl-k400` Version 1, Accelerator None,
  Save & Run All; reported by the owner 17:51–17:57 UTC+6.
- Upload check (`k400_run.py verify-upload`): **UPLOAD CHECK: PASS (every file identical to the desktop
  package)** — 532 files listed in `UPLOAD_MANIFEST.csv` (400 videos, 122 code files, 10 data metadata
  files), missing 0, different 0 (SHA-256 + size). The 3 files not listed are `UPLOAD_MANIFEST.csv` itself,
  `PACKAGE_INFO.json` and `README_UPLOAD.md` (written after the manifest; `kaggle/src/k400/package.py`);
  Kaggle shows 535 files.
- Split checks on the uploaded files (`k400_run.py verify --require-videos`, exit code 0): **RESULT: PASS
  (10 passed, 0 failed, 0 skipped)** — 400 rows; train 320 / val 40 / test 40; 398 groups, none crossing;
  no SHA-256 or normalised sentence crossing or duplicated; 3456/3457/3458 all in train; S1 partition kept
  (`split == s1_split` for all rows — `S1_v0.csv` is not uploaded); 400 files, names and SHA-256 equal;
  no file in two folders; SPLIT_LOCK.json: 4 manifests match their locked hashes.
- Final list: PASS every uploaded file identical · PASS all 10 split checks · PASS counts 320/40/40 →
  **NOTEBOOK RESULT: PASS**.
- Reading problem found by the owner: notebook 01 also displays `SPLIT_REPORT.md`, whose section 7 is the
  selection-time snapshot (7 passed, 3 skipped — written before the videos were copied). The owner first
  took that block for the live result; the live Step 2 output (above) settles it. Improvement proposed in G18.

## 2026-10-23 — kaggle400 Step D, notebook 00 (environment check) on Kaggle — PASS (measured)
- Setup: owner's Kaggle account, notebook `00_env_check_kaggle` imported from `kaggle/notebooks/`, input
  = PRIVATE dataset `bdsl-k400` Version 1, Accelerator GPU T4 x2, Internet On, run with
  Save Version → Save & Run All (version "run 1"), 2026-10-23 (reported 17:36 UTC+6). Values as reported by the owner.
- Machine (measured): 2 × Tesla T4 (`gpu_count` 2; training uses `cuda:0`); Python **3.13.15**; PyTorch
  2.11.0+cu128, CUDA 12.8, cuDNN 91900; 4 CPU cores, 33.7 GB RAM; Linux 6.18.48+ x86_64; free disk
  **20.9 GB of 21.0 GB** in `/kaggle/working`.
- Code provenance: commit `933e9032ac3a3664e447c4e658a335f0ed621ffa`, source "package"
  (CODE_VERSION.json), dirty: false.
- Dataset location: found automatically at `/kaggle/input/datasets/<owner>/bdsl-k400/` (unzipped
  folders; the guide assumed `/kaggle/input/bdsl-k400/` — the depth-independent search handled it).
- MediaPipe: **OK via the main route** (`pip install mediapipe==0.10.35 opencv-contrib-python==5.0.0.93`
  into `/usr/bin/python3`; no fallback); probe: numpy 2.1.3, cv2 5.0.0, mediapipe 0.10.35; one real
  dataset frame 1920 × 1080, orientation_meta 0.0, 33 pose points. Model `holistic_landmarker.task`
  13,683,609 bytes, SHA-256 = `configs/base.yaml` (`e2dab611…50c3f8`).
- Result: PASS GPU visible · PASS MediaPipe 0.10.35 on a real frame · PASS model SHA-256 →
  **NOTEBOOK RESULT: PASS**. 3 output files (0.0 MB) + `OUTPUT_HASHES.csv`; "carried over: 0 files" (expected).
- Note: Kaggle runs Python 3.13 (desktop 3.12, workspace tests 3.12); the remaining notebooks are the
  first runs of this code on 3.13.

## 2026-10-23 — kaggle400 Step B, desktop run 3 of `run_local_steps.ps1` — ALL 7 STEPS PASS (measured)
- Run by the owner 12:34 (UTC+6); log `kaggle/work/run_local_steps_20261023_123448.log`; 1.8 min.
- Steps 1–4 PASS (selection identical; 400/400 copies re-hashed identical; 10/10 split checks).
- Step 5: **209 passed** (42.4 s) on the desktop (Windows, project `.venv`).
- Step 6: local commit **`933e903`** (`933e9032ac3a…`), 93 files, no video/feature/checkpoint/zip/credential;
  code paths clean afterwards; **not pushed**.
- Step 7: `kaggle/work/upload/bdsl-k400-933e9032.zip`, **5,938,005,200 bytes** (5.94 GB; PowerShell and
  Windows show 5.53 GB because they count 1 GB = 1024³ bytes), 535 files: code 122 files (1.0 MB),
  metadata 13 (0.8 MB), videos train 320 (4,742.2 MB), val 40 (591.3 MB), test 40 (603.8 MB).
  `verify-package` re-hashed every entry: PASS.
- Found in the log: the desktop's git converts text files to CRLF (`core.autocrlf`), and `git archive`
  applies that, so `code/` in the zip has CRLF text files; `data/` comes from disk and is LF.
  Workspace check: the same setting (`core.autocrlf=true`) gives CRLF from `git archive` (110 CRLF text
  files in a smoke package); smoke chain A (00, 01, 03–09) and chain B (00, 02 with real MediaPipe
  extraction) on that package gave **identical PASS/FAIL lines** to the earlier LF smoke run, no errors.
  (Smoke FAILs are the expected ones: 50/6 clips instead of 320/40/40 / 400, no GPU in the workspace.)
  Conclusion: the CRLF code in this package is harmless. Proposal for a later package (not needed now):
  `git -c core.autocrlf=false archive` so `code/` is byte-identical to the repository.

## 2026-10-23 — kaggle400 Step B, desktop run 2 of `run_local_steps.ps1` (owner's desktop, measured)
- Run by the owner 12:26 (UTC+6); log `kaggle/work/run_local_steps_20261023_122606.log`; 1.3 min; 77.9 GB free.
- Steps 1–4 PASS again: re-selection identical; copy step re-hashed all copies (copied now 0, already
  present 400, 400/400 byte-identical, sources unchanged 400/400); `verify_split --require-videos` 10/10 PASS.
- Step 5: **208 passed, 1 failed** (41.2 s). Last run's Windows-path failure is gone. New failure:
  `tests/test_text2gloss.py::test_stop_and_resume_gives_identical_weights` (a pre-Session-8 test).
  Weights and epochs were identical; the metrics differed only in `train_seconds` (0.2 vs 0.1).
  Cause: Session 8 added wall-clock `train_seconds` inside the per-seed quality metrics (`agru`,
  `model_b`), and the older resume tests compare those dicts exactly, so they passed only when the
  rounded times happened to match (also true of `test_gloss2motion.py:163`). Steps 6–7 did not run.
- Fix (workspace): both trainers keep time in `metrics["train_seconds"][seed]`, outside the quality
  metrics; readers updated (report table T3, notebooks 04/05 one line each; cell ids unchanged). The old
  tests were left unchanged. New assertions in `test_k400_training.py`: resumed and straight Model B
  metrics identical; no timing key in any per-seed quality dict; T3 training time filled. Check: both old
  resume tests passed 3 times with a fake clock jumping up to 50 s per reading. Workspace suite:
  **209 passed**.

## 2026-10-23 — kaggle400 Step B, desktop run 1 of `run_local_steps.ps1` (owner's desktop, measured)
- Setup: DESKTOP-4NDR99B, `D:\sign_avatar_cse498r`, git 2.52.0.windows.1, uv 0.10.8, branch main at
  `acb711c`; 83.4 GB free on D:. Run by the owner 2026-10-23 12:07 (UTC+6); log
  `kaggle/work/run_local_steps_20261023_120715.log` (gitignored); total 1.7 min.
- Results:
  - Step 1 pre-checks PASS. Step 2 re-selection on the desktop **identical** (same 400 clips, 3 split
    manifests, subset_manifest without `sha256_copy`, G0 corpus); OOV numbers identical to the workspace.
  - Step 3 copy: **400/400 copies byte-identical** (SHA-256 source = copy = manifest_v1), 400 copied now,
    sources unchanged (size + mtime) 400/400, **5.94 GB**, 21 s; SPLIT_LOCK.json written (videos digest
    `ec1f61a2…`). Checked in the workspace afterwards: lock paths use `/`, files are LF, and the lock
    written on Windows also passes check 10 on Linux.
  - Step 4 `verify_split.py --require-videos`: **10/10 PASS**.
  - Step 5 tests: **208 passed, 1 failed** (52.7 s). Failure:
    `test_setup_restores_earlier_outputs_without_overwriting` — `restore()` reported conflicts with the
    Windows separator (`outputs\x.json`); a real portability bug (report text differed per OS), not a test
    flake. Steps 6–7 (commit, package) did not run; nothing committed, nothing pushed.
- Fix (workspace, same day): `restore()` reports `rel.as_posix()`; a re-run of the copy step now replaces its
  own SPLIT_REPORT section (no duplicate) and adds a dated "Re-check" line to the DATASET_WORK_LOG entry
  (first run kept). Test extended. Workspace suite: **209 passed**. Desktop re-run pending.

## 2026-10-23 — kaggle400 Step A — workspace checks (AI cloud workspace, NOT the desktop)
- Setup: the AI's Linux workspace (Python 3.12.3; numpy 2.4.6, pandas 3.0.3, PyYAML 6.0.3, mediapipe
  0.10.35, opencv-contrib 5.0.0.93, torch 2.14.1+cu130 on CPU — no GPU, sacrebleu 2.6.0, pytest 9.1.1).
  Read-only copies of the code, configs, tests, `manifest_v1.csv`, `S1_v0.csv`, the pilot selection and the
  50 pilot feature files (derived data) were staged from the desktop. **No video was copied.** The desktop
  had no shell this session, so nothing here ran on the desktop or on Kaggle.
- Metric(s) / checks and results:
  - Existing suite before any change: 140 passed (workspace).
  - After Session 8: **209 passed** (26 s; incl. 69 new kaggle400 tests). Also 209 passed with
    pandas 2.2.3 + numpy 2.1.3 (older versions a Kaggle image may have); pins restored afterwards.
  - Input hashes: manifest_v1 `2ff133cf…`, S1_v0 `40481a5f…` = their meta files.
  - Selection (seed 20261023): train/val/test **320/40/40** clips, 318/40/40 leakage groups (398 total);
    10 + 10 minimal-pair held-out clips, 20 train siblings, 14 vocabulary-support clips; 4 clips also in
    pilot50; total source size 5.94 GB; longest clip 22.1 s. Shares per split within ≈1.5 percentage points
    of the pool for every stratum (SPLIT_REPORT.md §5).
  - OOV vs the train vocabulary (416 word types): val 35/169 tokens = **20.7%** (22/40 sentences with an
    OOV word), test 21/173 = **12.1%** (16/40).
  - verify_split checks 1–7 PASS (8–10 need the copies + lock: desktop step).
  - G0 corpus file (1,398 words from all 5,010 sheet sentences) reproduces all 50 pilot G0 drafts
    exactly; G0 files: train `aa36b9a4…`, val `a77cf8bd…`, test `9960a5b8…` (canonical SHA-256).
  - mediapipe 0.10.35 (py3-none-manylinux_2_28_x86_64) and opencv-contrib 5.0.0.93 (cp37-abi3) wheels exist
    for Python 3.10–3.14 on Linux (pip download check) — the Python version should not block the main route.
  - Smoke test of the notebooks on a simulated Kaggle filesystem (/kaggle/input, /kaggle/working,
    KAGGLE_KERNEL_RUN_TYPE set; package built from a scratch git commit; tiny epochs via K400_EXTRA_SETS):
    - chain B (6 synthetic videos, one with a 270° rotation flag): 00 and 02 ran; MediaPipe probe OK on a
      real decode; extraction 6/6, feat_ver **fa89892d4908** (= the pilot), privacy OK, rotation OK.
    - chain A (the 50 pilot clips as a stand-in: dummy video files + the real pilot features in place of
      02's output): 00, 01, 03–09 all executed without errors; 01: upload check + 10/10 split checks PASS;
      03: G0 IDENTICAL; 04: resume test PASS; 07: freeze → val → final test → lock; 08: 18 tables + 8
      figures + RESULTS_SUMMARY.md; 09: 5 skeleton videos. Expected FAILs only: no GPU in the workspace,
      50 instead of 400 clips.
    - Consistency: on the 5 pilot test clips the new evaluation code gives the same baseline numbers as the
      Day 4 pilot report (B0 body MPJPE 0.221, hands 58.2/59.7 mm; B1 0.270, 63.2/75.2 mm, velocity ratio 0.99).
  - MediaPipe fallback route (uv-made Python 3.12 + desktop pins): probe OK and extraction 3/3 with
    feat_ver fa89892d4908 after the plot-backend fix below.
- Notes: bugs found by these tests and fixed before delivery — (1) the training lock check opened the test
  manifest (now train/val only; final evaluation checks all); (2) two runs started in the same second shared
  a folder and the second would have resumed the first; (3) `--not-for-paper` did not mark clean-code runs
  (the resume-test runs could have been frozen); (4) prediction required targets; (5) MediaPipe/TFLite log
  noise in notebooks; (6) the model download and fallback environment would have been saved as Kaggle
  output (now /tmp); (7) child Pythons inherited Jupyter's MPLBACKEND and the fallback crashed (now Agg).
  All smoke-test numbers are pipeline tests, never results. Pending: the desktop run (copy, verify, tests,
  commit, package) and every Kaggle run.

## 2026-10-22 — Git publish (Session 7)
- Setup: Owner explicitly requested commit and push on `main`.
- Metric(s) / checks: `git diff --check`; confirmed the mock pilot annotation CSV marks rows with
  `is_mock=true` and notes that they are not video-verified; pushed `main` to `origin`.
- Result: Commit `62e719e` created; push advanced `origin/main` from `edadec9` to `62e719e`.
  No test suite was run for this documentation-only commit; the preceding audit recorded 140 passing
  tests.
- Notes: The push included six earlier unpublished commits, including the clearly marked TEST run and
  mock review data. The broader push policy remains open for owner review.

## 2026-10-22 — Audit + report generation (Session 6)
- Setup: read-only audit of the repository, `work/`, git, hardware and PDF tools; then (owner-approved)
  the two reports. `.venv` unchanged (no installs). PDFs built with system Python 3.14.4 +
  markdown-it-py 4.2.0 and headless Google Chrome (`research/reports/build_reports.py`); checked with
  pdf.js 4.10.38 (jsDelivr) in the browser pane.
- Metric(s) / checks and results:
  - **Hashes:** manifest_v1 `2ff133cf…`, S1_v0 `40481a5f…`, pilot selection `8affc876…` equal their
    meta files; holistic model `e2dab611…`; VRM `1995f174…`.
  - **Pilot copies:** 50/50 SHA-256 match `pilot50_manifest.csv` (40/5/5).
  - **Leakage re-check on S1 v0:** 0 SHA-256 / 0 sentences / 0 groups across splits.
  - **Representative clips:** 3,456; 25,286.8 s ≈ 379,301 frames at 15 fps.
  - **Runs:** 12 current + 6 superseded folders; all 60 checkpoint files load; every run has its
    run/metrics files; every `run.json` records `dirty=True`.
  - **pytest:** 140 passed. **gloss-validate:** exit 1 (normal), exit 0 (`--allow-test-data`).
  - **Hardware:** Ryzen 5 3500X 6C/6T, 23.9 GB RAM, RX 570; D: 83.4 GB free, C: 121.7 GB free.
  - **Line endings:** `core.autocrlf=true`, no `.gitattributes`; annotation CSV working copy
    `9cd37d3d…` vs committed blob `a0be4e91…` (identical after removing CR).
  - **Training code:** no `.to(device)` in `src/bdsl/models/` → CPU only.
  - **Notebooks:** all 7 saved without outputs; only 00 was ever executed.
  - **PDFs:** `PILOT_TEST_VERSION_COMPLETE_REPORT.pdf` 19 pages (813,922 B);
    `FULL_DATASET_EXECUTION_PLAN.pdf` 31 pages (1,168,225 B). Text extractable on every page; all
    Markdown headings present (29 / 120); all 7 figures present (checked by text inside each
    diagram); "Page n of N" on every page except the title page; Bangla text intact; spot pages
    checked visually (tables, code blocks and figures fit).
- Notes:
  - My own build-script bugs, fixed: image paths not rewritten (first PDFs had only alt text, and my
    first figure check wrongly passed on that alt text); Chrome reused cached SVGs; the chart font
    was missing on Windows.
  - The pilot PDF could not be replaced while Adobe Acrobat Reader held it open; after the owner
    quit Acrobat, the final build was written at 21:14:43 and verified.
  - The table of contents links to sections but has no page numbers.

---

## 2026-10-22 — Day 5 — retargeting, skeleton video, avatar viewer, end-to-end demo ("pipeline test")
- Setup:
  - Command: `bdsl.cli demo --sentence <3246>` → `work/demo/demo_20261022T141520Z/`.
  - Text → gloss by G0. Model B = run `gloss2motion_gloss_pilot50_20261022T133822Z`, seed 42, best
    checkpoint (SHA-256 b7639820…). B1 = training clip 3225.
  - Post-processing: One-Euro filter (min cutoff 1.0, β 0.3) on body + hands; hands blend to rest
    over 3 frames where missing.
  - Retargeter rt-v1; avatar = CC0 VRoid `Base_Female.vrm` (VRM 0.x, SHA-256 1995f174…).
  - Viewer: three 0.186.1 + @pixiv/three-vrm 3.5.5 from jsDelivr, served by `http.server` on
    127.0.0.1, checked in the built-in browser.
- Measured before building:
  - MediaPipe "left shoulder" x > "right shoulder" x in 50/50 clips; y points down.
  - The hand world wrist equals the pose wrist (distance 0.000 m), so hands and pose share one frame.
  - The VRM declares CC0 in its own metadata. It has 54 humanoid bones, including 30 finger bones and
    upperChest (G5 answered).
  - Expression presets: a/i/u/e/o, blink (both, left, right), joy, angry, sorrow, fun (no "surprised").
- Checks and results:
  - Demo: G0 gloss "আমি স্কুল? যাই?", no unknown tokens. Model B predicts 91 frames; B1 = 3225
    "আমি সোমবার স্কুল এ যাই", 79 frames, hand coverage L 0.81 / R 0.51.
  - Hash checks (inputs, vocab, standardiser vs the run) all pass.
  - Round-trip, Python canonical T-pose, all 50 pilot recordings (4,806 frames): body / hands /
    fingers / head max ≤ 2.5e-6° (exact by construction; checks the quaternion maths).
  - Round-trip on the real avatar (three-vrm, raw bones after normalised → raw transfer), mean (max):
    - Model B: body 0.50° (3.42°), hand frames ~0° (n=182), fingers ~0° (n=2730);
    - B1: body 0.35° (2.79°), hand frames ~0° (n=104), fingers ~0° (n=1560).
    The body error is not broken down per bone. A likely source: the torso check measures from the
    hips, while the spine rotates around its own joint.
  - Avatar sides: after `rotateVRM0`, leftUpperArm x = +0.108 and rightUpperArm x = −0.109, so the
    avatar's left is on screen right, the same as the skeleton video.
  - Skeleton video: 91 frames, 15 fps, 960×570, two labelled panels; the B1 panel holds its last
    frame marked "(ended)".
  - Viewer: plays at 15 fps (30 frames in 2 s), no console errors. Mirror mode runs. "Record one
    pass" produced a 1.1 MB `.webm`, offered as a save link; it was not downloaded.
  - `uv run pytest`: 140 passed (15 new in `tests/test_avatar.py`).
- Notes:
  - A pipeline test only; nothing here is checked by a BdSL-competent person (`LIMITATIONS.md` in
    the demo folder).
  - Bugs found and fixed during the run:
    - a zero-length hand vector crashed the frame solver;
    - a negative first time-step crashed the viewer;
    - fingertip bones were measured with the previous bone's direction in the first viewer
      round-trip (mean 19°), fixed by measuring each fingertip bone's own rotation;
    - the VRM path under `avatar:` changed the config hash when the work folder moved (moved to
      `paths:`).

---

## 2026-10-22 — Day 4 — Model B pilot (gloss → motion), ablation T, B0/B1 ("pipeline test")
- Setup:
  - Environment: desktop CPU, torch 2.14.1+cpu, 2 threads per run (OMP/MKL_NUM_THREADS=2).
  - Data: pilot50_v1 (40/5/5), features `fa89892d4908`. Inputs: G0 `gloss_auto` (markers removed)
    plus G0 tag tokens, or the normalised Bangla words (ablation T). Reviewed glosses are not used.
  - Frames: 208 values (9 body points in shoulder widths; wrist-relative hands; 52 blendshapes;
    head rotation), standardised on the train clips.
  - Model B: NAR Transformer d 192, 4 heads, 3+3 layers, ff 512, dropout 0.1; 2,663,441 parameters
    (gloss vocab 100). AdamW 5e-4, batch 8, patience 60 on val masked L1. Loss weights: hands ×2,
    λ_v 0.5, λ_len 0.1 (ADR-0026).
- Measured before the runs:
  - Hand world points are NOT hand-centred: |wrist| p50 0.551 m (p5 0.399, max 0.854), while wrist
    → middle fingertip p50 0.128 m. Features were changed to wrist-relative hands, and the runs
    made before that change were superseded.
  - Feature NaNs match the masks exactly. Shoulder width 0.309–0.339 m.
- Checks and results:
  - Unit tests: 14 new, 125 total pass. They cover the masked loss (zero gradient and no effect
    from missing or padded values), gap interpolation, the layout, metrics, B0/B1, model shapes,
    resume and the input guard.
  - Overfit 1 clip (`…overfit1…T133821Z`): train masked L1 0.808 → 0.041 (5.1%) in 400 epochs.
  - Overfit 40 clips (`…overfit40…T134024Z`): 0.707 → 0.136 (19.2%). Train MPJPE body 0.107 vs B0
    0.216; hands 23.8/24.8 mm vs B0 51.8/59.6 mm.
  - Full runs (`gloss…T133822Z`, `text…T133822Z`), 3 seeds each. Gloss best epochs 37/26/38; text
    best epochs 48/45/36. Model B values are the mean over 3 seeds (sd ≤ 0.01 body, ≤ 6 mm hands).
    Body and DTW are in shoulder widths, hands (L/R) in mm, duration error in seconds:

    | split | method | body | hands L / R | DTW body | duration err | velocity ratio | hand-energy ratio | diversity ratio |
    |---|---|---|---|---|---|---|---|---|
    | val | B (gloss) | 0.220 | 63.7 / 57.2 | 0.199 | 3.18 | 0.25 | 0.07 | 0.32 |
    | val | B (text) | 0.217 | 60.0 / 61.1 | 0.199 | 2.99 | 0.30 | 0.09 | 0.39 |
    | val | B0 | 0.235 | 63.2 / 57.1 | 0.215 | 3.20 | 0.23 | 0.05 | 0.00 |
    | val | B1 | 0.244 | 73.4 / 69.0 | 0.210 | 3.76 | 1.06 | 1.30 | 0.89 |
    | test | B (gloss) | 0.224 | 55.9 / 65.3 | 0.209 | 1.91 | 0.20 | 0.05 | 0.27 |
    | test | B (text) | 0.224 | 58.4 / 65.1 | 0.207 | 2.28 | 0.24 | 0.07 | 0.39 |
    | test | B0 | 0.221 | 58.2 / 59.7 | 0.208 | 2.08 | 0.17 | 0.04 | 0.00 |
    | test | B1 | 0.270 | 63.2 / 75.2 | 0.233 | 2.03 | 0.99 | 1.64 | 1.01 |

  - Kill-and-resume: a seed-42 gloss process was force-killed at epoch 50, then `--resume`
    (`…T134800Z`). Last and best checkpoints are weight-identical to the full run, and the metrics
    are identical.
- Notes:
  - Pilot "pipeline test" only (5 items per split, signer-dependent).
  - Model B and ablation T are about as good as mean motion (B0) on held-out clips and move far
    less than real signing (velocity ratio 0.2–0.3). B1 moves realistically but replays another
    sentence. Gloss vs text input shows no clear difference at this size.
  - DTW-MJE is computed for val/test only (cost).
  - The first seed's predictions for all 50 clips are in `seed42/predictions/` for Day 5.
  - Bugs found and fixed in my own code during the run: a too-coarse time code; hand coordinates not
    wrist-relative.

---

## 2026-10-22 — Day 3 Step 1 — Model A pilot, TEST mode (fake review data; ADR-0025)
> **TEST RUN.** The references are fake: they were derived from the sentence text, and no video was
> watched. None of these numbers is a Model A result. G0 is favoured because the references were
> made by editing its drafts.
- Setup:
  - Environment: desktop CPU, torch 2.14.1+cpu, sacreBLEU 2.6.0, branch `test-run-fake-review`
    (code commit `de6db35`), later merged into `main`.
  - Data: pilot50_v1 (40/5/5), `annotations/pilot50_v1_gloss_v01.csv` with 50 rows `team_reviewed`,
    `is_mock=true`. Command: `train-text2gloss --allow-test-data`.
  - A-GRU: emb 128, BiGRU 256, Bahdanau 256, GRU decoder 256, dropout 0.2, Adam 1e-3, batch 8,
    label smoothing 0.1, patience 30 on val greedy WER, beam 4 at the end.
  - Vocab (train only): src 98, tgt 88 (incl. 4 specials and the tag tokens). 1,713,752 parameters.
- Checks and results:
  - Guard: `gloss-validate` without the option → exit 1 (100 problems: 50 mock, 50 "not
    video-verified"). With the option → exit 0, `usable_for_training` 50. `train-text2gloss` without
    the option → exit 2 "Refusing to train". A split that differs from the manifest is refused
    (unit test).
  - Overfit: 1 sentence → 100% exact (beam) at epoch 4; 40 train sentences → 100% exact at epoch 12
    (`…overfit1…T125750Z`, `…overfit40…T125800Z`).
  - Full run `TEST_text2gloss_pilot50_20261022T125820Z`, 46 s. Seeds 42/43/44 stopped at epochs
    39/50/41 (best 9/20/11). G0 vs A-GRU (mean ± sd over 3 seeds):

    | split | G0 WER | G0 exact | A-GRU WER | A-GRU exact | A-GRU tags | A-GRU BLEU-4 | A-GRU chrF |
    |---|---|---|---|---|---|---|---|
    | train (40) | 34.5 | 15% | 1.4 ± 1.5 | 94% | 99% | 97.2 | 98.8 |
    | val (5) | 33.3 | 20% | 68.3 ± 7.3 | 0% | 87% | 8.4 | 33.8 |
    | test (5) | 33.3 | 0% | 69.8 ± 13.7 | 0% | 87% | 9.7 | 38.6 |

  - Kill-and-resume: a seed-42 process was force-killed after epoch 20, then `--resume`. The last and
    best checkpoints are weight-identical to the uninterrupted run, with identical metrics
    (`…T130107Z`). Resuming with other seeds is refused (exit 2).
  - Labels: 0 files under `work/runs/` lack the `TEST_` prefix. Every JSON file and checkpoint has
    `TEST_RUN: true`, and every log line starts with `[TEST]`.
  - `uv run pytest`: 111 passed.
- Notes:
  - The A-GRU memorises its 40 sentences. On held-out sentences it outputs near-copies of training
    sentences (e.g. 3323 → "তোমার প্রিয় রং কি" for all seeds). With 5 items per split, one item
    moves a score by 20 points.
  - BLEU-4 is 0 for any gloss under 4 tokens, so gloss WER is the main score.
  - Two bugs found and fixed: the overfit stop is now judged with beam search; resume now keeps
    the run's seeds. The superseded folders are `…overfit1…T125651Z`, `…overfit40…T125701Z` and
    `…T125920Z`.

---

## 2026-10-22 — Notebooks — structural check at the end of Session 3 (not executed)
- Setup: new thin notebooks `notebooks/01_manifest.ipynb`, `02_extract.ipynb`, `03_gloss.ipynb`
  (call `bdsl.cli.main` and package functions; paths from config only), plus the existing
  `00_env_check.ipynb`. Checked with nbformat 5.11.1 and Python `ast` in `.venv`; no cell was run, so
  no data was read.
- Metric(s) / checks: valid nbformat; no outputs and no execution counts; every code cell parses;
  imports come from `bdsl`; no absolute machine paths; the CLI commands they call exist; the config keys
  and functions they use exist.
- Result: all 4 notebooks pass.
  - `00_env_check`: 5 cells (3 code).
  - `01_manifest`: 8 cells (6 code): manifest, split, pilot-select; `pilot-copy --confirm` is
    commented out behind the approval note.
  - `02_extract`: 4 cells (3 code): extract (pilot50, VIDEO mode).
  - `03_gloss`: 5 cells (4 code): gloss-draft, gloss-validate.
  pytest: 93 passed (unchanged).
- Notes: running 01–03 would re-read data. The manifest resumes from its hash cache, extraction skips
  finished clips, and gloss-draft rewrites the identical file or refuses if rows are reviewed. Not done
  this session.

## 2026-10-22 — Annotations — Day 2 Step 2: gloss convention v0.1 + G0 drafts (Session 3)
- Setup:
  - `.venv` as before (no new packages).
  - Code: `src/bdsl/text/{gloss_rules,annotations}.py`; `bdsl.cli gloss-draft --data pilot50` and
    `gloss-validate`.
  - Inputs: FinalSheet2.xlsx (sentence text only, for the R5 word list) and
    dataset/pilot50_v1/pilot50_manifest.csv. No video opened.
  - Config hash 1563eb579556.
- Metric(s) / checks: rows and statuses; determinism (re-run SHA-256); validation of the real file;
  validator and overwrite-guard unit tests; input SHA-256 before/after; pytest.
- Result:
  - **Drafts:** `annotations/pilot50_v1_gloss_v01.csv` has 50 rows, all `auto_draft` (annotator
    `auto:G0-v0.1`, is_mock=false, reviewer fields empty). A re-run is byte-identical (SHA-256
    bdacd8355c4a…).
  - **G0 v0.1 over the 219 pilot tokens:**
    - R0 pronoun 46; R1 negation 4; R2 wh-word 1; R2b কি/কী 4;
    - R3 number 1; R4 Latin 1;
    - R5 genitive stem (`~`) 5;
    - R6 no rule (`?`) 157.
  - **gloss-validate:** 0 problems; 0 rows usable for training (no reviewed rows; REVIEWERS.csv is
    header only).
  - **Unit tests:** invalid rows are rejected:
    - a reviewed row with an unregistered reviewer;
    - an expert status from a team-role reviewer;
    - a missing gloss_reviewed; a future review date;
    - a mock row; a wrong sentence_norm; a bad status;
    - reviewer fields on a draft; an unknown index;
    - a rejected row without a note; the reviewer code "MOCK".
    The `gloss-draft` command refuses to overwrite a file with a reviewed row (the file stays
    byte-identical).
  - **Inputs unchanged:** FinalSheet2.xlsx and pilot50_manifest.csv SHA-256 identical before and after.
  - **pytest:** 93 passed (26 new).
- Notes:
  - One bug in my own tests (expected outputs were passed through norm_v1, which strips `?`); fixed
    before the real run.
  - G0 output is a pseudo-gloss. 157 of 219 tokens are left to the reviewer.

## 2026-10-22 — Features — Day 2 Step 1: MediaPipe extraction + QC on pilot50_v1 (Session 3)
- Setup:
  - `.venv` as before (no new packages).
  - Code: `src/bdsl/features/{layout,extract,qc}.py`; `bdsl.cli extract --data pilot50 --mode both`.
  - Inputs: the 50 pilot copies (`dataset/pilot50_v1/videos/`). Originals not opened.
  - Process: OpenCV decode with rotation; nearest-timestamp resampling to 15 fps; a fresh
    HolisticLandmarker per clip; blendshapes on; documented default thresholds; 5 worker processes.
  - Config hash f382a31af899.
- Metric(s) / checks: per-clip QC; VIDEO vs IMAGE comparison; privacy check of every .npz;
  kill-and-resume; pilot-copy SHA-256 and original size + mtime; pytest.
- Result:
  - **Extraction:** VIDEO feat_ver `fa89892d4908` and IMAGE feat_ver `395e878f9861`: 50/50 clips
    each, 0 failures. 4,806 grid frames per mode (from 9,613 source frames).
  - **Run time:** VIDEO 138.8 s, IMAGE 129.2 s; 4 min 33 s in total. Median 84 ms per detection with
    5 processes in parallel (25 ms single-process in the smoke test). About 7.4 MB per mode.
  - **QC, VIDEO mode, mean over clips:**
    - Coverage: pose 99.95%, face 99.4%, left hand 69.7%, right hand 35.7%, both hands 25.9%,
      any hand 79.5%.
    - Longest hand gap: left median 0.67 s (max 4.9 s); right median 1.7 s (max 11.9 s, clip 792).
    - Forearm-length coefficient of variation ≈ 0.15.
    - Wrist jitter: left 15.8 m/s², right 19.0 m/s².
    - ts_cv: max 0.064 (median 0).
    - Hand-side agreement with body wrists: median 0.90, minimum 0.49.
    - Median head |yaw|: 2.4°.
  - **By recording type** (VIDEO, mean coverage left / right / both; median agreement):
    - portrait (38): 0.760 / 0.251 / 0.229; 0.771
    - landscape (9): 0.586 / 0.725 / 0.404; 1.000
    - low-res (3): 0.230 / 0.602 / 0.208; 0.985
    - Left > right in 40 of 50 clips.
  - **VIDEO vs IMAGE** (`compare_pilot50.json`):
    - any hand +0.24 points for VIDEO (18 clips higher, 17 lower, 15 equal); both hands −0.18 points;
    - wrist jitter VIDEO 15.8 / 19.0 vs IMAGE 19.6 / 24.8 m/s² (left / right).
    - Owner chose VIDEO mode (ADR-0023).
  - **Privacy:** 150 .npz files checked (both modes and the resume test). No unexpected keys, no
    478-point face mesh, no image arrays.
  - **Kill-and-resume (VIDEO):** killed with 10 clips done and 0 temp files. The resume extracted 40;
    all 50 clips are array-identical to the uninterrupted run, so the extraction is deterministic.
    No leftover processes.
  - **Data unchanged:** the 50 pilot copies still match `pilot50_manifest.csv` (SHA-256); the 50
    originals' size + mtime are unchanged.
  - **pytest:** 67 passed (13 new: resampling, ts_cv, head rotation, QC maths, privacy check,
    feat_ver, read_meta).
- Notes:
  - QC values are reported without thresholds (open_questions G9).
  - Which real hand MediaPipe calls "left" is unknown (mirroring; open_questions G8).
  - Head rotation is an approximation from 4 face points; signs follow the code's convention.
  - Full-set estimate from the pilot rate (≈ 35 grid frames/s with 5 processes; ≈ 533k grid
    frames): about 4–4.5 h per mode. An estimate, not measured.

## 2026-10-22 — Dataset — Day 1 Step 2: manifest v1, split S1 v0, pilot50_v1 (Session 3)
- Setup:
  - `.venv` as in Day 1 Step 1, plus pandas 3.0.3 and openpyxl 3.1.5 (owner-approved; `uv.lock` now
    91 packages).
  - Code: `src/bdsl/{text,data}/`, `src/bdsl/cli.py`.
  - Commands: `uv run python -m bdsl.cli manifest --data full | split | pilot-select |
    pilot-copy --confirm`.
  - 6 worker processes. All 5,010 videos and the sheet were read-only.
- Metric(s) / checks:
  - ID set vs sheet; decodability; source size + mtime of all 5,010 videos and the sheet SHA-256,
    before and after;
  - exact duplicates; leakage groups; leakage checks on the real split; balance;
  - determinism (re-run hashes); pilot quotas; SHA-256 of the 50 copies; pytest.
- Result:
  - **Manifest v1** (2026-10-22T07:05Z; CSV SHA-256 2ff133cf6bb2…; config hash f7aa5765c6a6):
    - Time: 2 min 23 s wall (probe 138 s).
    - Files: 5,010 rows; ID set equals the sheet; 0 missing, 0 extra, 0 decode failures.
    - Duplicates: 3,456 unique SHA-256 (= representatives).
    - Sentences: 3,378 unique `norm_v1` sentences (NFC + `। . ? ! ,` → space + collapsed whitespace;
      990 rows change under NFC).
    - Leakage groups: 3,376 (size histogram 1:1915, 2:1380, 3:35, 4:30, 5:3, 6:7, 7:2, 8:1, 9:1,
      11:2). 0 label conflicts.
    - Video properties: portrait 4,302 / landscape 708; rotation 0°:3,142, 270°:1,838, 90°:18,
      180°:12; codec h264 2,819, hevc 2,181, VP90 10; 71,206,505,652 B; 1,059,409 declared frames;
      Σ(n_frames/fps) = 35,527 s (9.87 h).
    - Spot checks: 0.mp4 and 2.mp4 stored/display sizes agree with Day 1 Step 1.
  - **Sources unchanged:** size + mtime identical for all 5,010 videos, and the sheet SHA-256
    identical — before the run, after it, and after copying the pilot.
  - **Split S1 v0** (salt S1-v0, 80/10/10 by sha256(salt|group_id); CSV SHA-256 40481a5faedc…):
    - Groups 2,700 / 357 / 319 (80.0 / 10.6 / 9.4%).
    - Representative clips 2,759 / 368 / 329.
    - Leakage problems: none. No group, SHA-256, sentence or known link crosses splits.
    - The colour cluster (group g3456, 6 clips) is entirely in train.
  - **Balance, train / val / test (representatives):**
    - tokens 1–2: 112/13/5; 3–4: 1,619/221/191; 5–6: 953/126/123; 7+: 75/8/10
    - question (indicative): 171/20/15; negation (indicative): 165/25/18
    - landscape: 288/35/31
    - resolution 1080: 2,127/298/268; 720: 484/59/45; low (<500 px): 148/11/16
  - **pilot50_v1** (selection SHA-256 8affc876aace…; config hash 08230f0a1b63):
    - Counts and quotas: 40/5/5 from a pool of 3,378; quotas met (landscape 9, low-res 3, all
      duration quartiles: q1 15, q2 21, q3 6, q4 8); hard share 0.24.
    - Composition: 6 minimal-pair families × 4 train clips, plus 16 diversity train clips.
    - Held-out: chosen after the train clips. Option B (owner, ADR-0022): 6 of 10 held-out clips
      use only pilot-train words; 4 keep unseen words, listed per clip.
    - Copies: 50/50 SHA-256 identical to the manifest and the sources (723 MB).
  - **Determinism:** split and selection re-runs gave byte-identical CSVs.
  - **pytest:** 54 passed.
- Notes:
  - The 2026-10-22 count of 3,379 unique sentences (Phase 1 checks) used no NFC; with NFC it is
    3,378, matching 2026-10-21.
  - Indicative tags are word lists, not annotation: e.g. "সব সময়" ("always") counts as a time
    word. The sheet contains no `?`.
  - Before the first real run, my own code had three bugs, found by the tests or a manual review:
    - a pandas `index` column clashed with the row-tuple method;
    - synthetic test data used Latin digits;
    - stale wording in the generated protocol.
    All are fixed.
  - The first pilot list (option A, family siblings only) gave 1/10 held-out clips with seen words
    only. It was never copied.
  - The manifest meta records an earlier config hash than the pilot: only the `pilot` section
    changed afterwards, and that section is not used by the manifest or the split.
  - Timestamp irregularity (ts_cv) is measured during Day-2 extraction.

## 2026-10-22 — Environment + config — Day 1 Step 1 (Session 3)
- Setup:
  - Machine: desktop DESKTOP-4NDR99B, Windows 11 Pro.
  - Project `.venv` created with uv 0.10.8: CPython 3.12.13. Packages from `uv.lock` (88 resolved):
    mediapipe 0.10.35, opencv-contrib-python 5.0.0.93 (opencv-python absent), numpy 2.4.6,
    PyYAML 6.0.3, torch 2.14.1+cpu, matplotlib 3.11.2, pytest 9.1.1, ipykernel 7.4.0,
    nbclient 0.11.0, nbformat 5.11.1.
  - Model `work/models/holistic_landmarker.task`, downloaded from the official float16/latest URL:
    13,683,609 B, SHA-256 e2dab61191e2dcd0a15f943d8e3ed1dce13c82dfa597b9dd39f562975a50c3f8 —
    identical to both copies in the earlier project. The hash is pinned in `configs/base.yaml`.
  - `notebooks/00_env_check.ipynb` executed headless (nbclient) → `work/reports/env_report.json`
    (gitignored).
  - Git at 1809048 plus uncommitted changes.
- Metric(s) / checks: pytest; the 8 env-check checks; an alternate BDSL_WORK_DIR; SHA-256 of the 2
  rotation clips before and after; git diff under dataset/.
- Result:
  - **pytest:** 30 passed.
  - **Env report:** overall pass, 8/8 checks (final run 06:50:41Z, config hash 0f64a5248617):
    - python: 3.12.13 inside `.venv`.
    - packages: all pins match; no OpenCV clash.
    - opencv_rotation:
      - 0.mp4: flag 270°; raw frame 1080×1920 (h×w) → auto-rotated 1920×1080 (portrait), one quarter
        turn, pixel-exact.
      - 2.mp4: flag 0°; frame unchanged at 1080×1920 (landscape).
    - mediapipe_holistic:
      - HolisticLandmarker present; created in 0.15 s.
      - Result fields: face_landmarks, pose_landmarks, pose_world_landmarks, left_hand_landmarks,
        left_hand_world_landmarks, right_hand_landmarks, right_hand_world_landmarks,
        face_blendshapes, segmentation_mask.
      - On 0.mp4 frame 96: 33 pose, 21 + 21 hand (image and world), 478 face, 52 blendshapes.
      - VIDEO mode works.
    - torch_devices: 2.14.1+cpu, 6 threads; CUDA no; MPS no; DirectML not installed.
    - write_permission: pass; no temp files left over.
    - cpu_benchmark:
      - 6 logical CPUs.
      - numpy 512×512 matmul ×20: 0.0187 s ≈ 287.7 GFLOPS (second run: 328.6).
      - MediaPipe IMAGE mode on 1920×1080: 33.4 ms/frame over 5 frames (first 38.3 ms, rest 32.1);
        second run: 36.6 ms/frame. Single-process smoke test only, not a full-dataset estimate.
  - **BDSL_WORK_DIR** pointed outside the project: every derived path moved, the config hash was
    unchanged, and the write test passed.
  - **Clip SHA-256** identical before and after: 0.mp4 ed3713970f46…1bb6, 2.mp4 111ece319ea3…1569.
    No git diff under dataset/.
- Notes:
  - The first notebook run failed `torch_devices` because of a bug in the check, not in torch: the
    expected sum of x @ x.T was hard-coded as 70 (correct: 83). The check now compares with numpy;
    the two later runs passed.
  - Windows-only warnings (zmq Proactor event loop; kernel over TCP) do not affect results.
  - Kaggle and Colab environments are not checked yet; the same notebook will report them.

## 2026-10-22 — Repository + dataset + environment — Phase 1 read-only checks (Session 3)
- Setup: Desktop DESKTOP-4NDR99B, system Python 3.14.4, OpenCV 5.0.0.93, pandas 3.0.3. Scripts in
  the session scratchpad only; nothing written to the project or dataset. Web: PyPI, npm registry,
  MediaPipe docs, GitHub API (unauthenticated).
- Metric(s) / checks: repo visibility; contents of SIGN_LANGUAGE_DATA/; sheet copy identity; Python
  installs; colour-cluster hashes and frame differences; token statistics; sample-clip headers.
- Result:
  - **Repo:** public (`visibility: public`); 50 sample videos in `origin/main`; no LICENSE file.
  - **SIGN_LANGUAGE_DATA/:** 5,012 entries = 5,010 MP4 + SESSION_LOG.md + FinalSheet2.xlsx; the
    copy's SHA-256 equals `initial_dataset/FinalSheet2.xlsx` (prefix 15348b36e11ea8f0); 71.2 GB in
    total.
  - **Python:** 3.14.4 (system) and 3.14.3 (uv); no 3.12; uv present; both opencv-python and
    opencv-contrib-python installed in system Python.
  - **Colour cluster:** 3456=5096, 3457=5100, 3458=5102 by SHA-256; all 1298×720, 30 fps, 181–183
    frames. Mean grey difference at 20 normalised positions:
    - 3456 vs 3458: 0.0 over the first 15 positions, 10.6–13.0 over the last 5;
    - 3456 vs 3457: 0.0–1.9, then 11.1–15.1;
    - 3457 vs 3458: 0.0–1.9, then 9.1–10.7;
    - within-clip reference ≈ 7.1–7.4.
  - **Sheet** (normaliser: `। . ? ! ,` → space, whitespace collapsed): 3,379 unique sentences;
    1,417 tokens; 646 in one sentence only; 2,872 sentences with all tokens seen elsewhere;
    2,588 in 1,086 one-word-difference families (largest 31).
  - **Sample headers:** 0.mp4 rotation 270°, 1.mp4 180°, 2.mp4 0°; fps 23.1–30.2.
- Notes:
  - The 3,379 vs 3,378 difference (2026-10-21) comes from different normalisers; the project
    normaliser will be versioned.
  - The cluster interpretation ("one recording edited onto three endings") is a proposal, not a
    verified fact.


## 2026-10-21 — Dataset + repository + environment — Read-only re-audit (Session 2)
- Setup:
  - Desktop `DESKTOP-4NDR99B`, Windows 11 Pro, system Python 3.14.4, pandas 3.0.3, openpyxl 3.1.5,
    OpenCV 5.0.0.93, PyAV 17.1.0, mediapipe 0.10.35.
  - Scripts lived in the session's temporary scratchpad only. They were not added to the repo and
    wrote nothing to the project or dataset.
  - Data: `dataset/initial_dataset/{FinalSheet2.xlsx, SIGN_LANGUAGE_DATA/, videos/}` and the old CSVs
    `D:\CSE498R\Sign_Language\CSE498R_v2\Sign_Language\outputs\{duplicate_groups,near_duplicate_groups}.csv`.
  - No frames decoded, except 3 single-frame rotation checks.
- Metric(s) / checks: sheet structure and counts; ID ↔ file mapping; sample ↔ full-set identity;
  duplicate-CSV consistency; header metadata of all files; rotation; packet-timestamp regularity;
  hardware/software; MediaPipe API.
- Result:
  - **Sheet:** `Sheet1` has 2 data columns (`Names`, `Index`); 5,010 rows, 5,010 unique Index (0–5460),
    0 blank sentences. Unique sentences: raw 3,414 · stripped 3,395 · punctuation-normalised
    (`। . ? ! ,` removed) 3,378. Vocabulary 1,398 whitespace tokens (20,974 tokens). Words per
    sentence 1–13, mean 4.19. Heuristic counts: 17 rows with Latin letters, 116 with digits, ~538
    question-like, ~264 negation-like (regex; indicative only).
  - **Files:** 5,010 MP4, 71,206,505,652 B; ID set == sheet Index set. All 50 `videos/` clips are
    SHA-256 identical to their `SIGN_LANGUAGE_DATA/` copies.
  - **Exact duplicates:** the old CSV has 1,516 groups / 3,070 files (1,486 pairs, 22 triples,
    8 quads). All groups are same-size, and 25/25 random groups are SHA-256 identical. All 14 same-size
    sets that differ from CSV groups were hashed and split exactly into CSV groups, so the CSV is
    complete for exact duplicates.
  - **After exact dedup:** 3,456 videos; 3,378 unique normalised sentences; 3,324 (98.4%) have one
    video, 41 have 2, 13 have 3–6.
  - **Index structure:** 1,424 of 1,516 second copies are at Index ≥ 4000.
  - **Label mismatches in exact groups:** 3 (3850/3851/5019/5020; 3882/3883/5017/5018; 1515/1569),
    all removed by punctuation normalisation. The colour near-duplicate cluster (old pHash CSV) was not
    re-checked.
  - **Codecs:** h264 2,819 · hevc 2,181 · vp9 10.
  - **Rotation (OpenCV `CAP_PROP_ORIENTATION_META`):** 0° 3,142 · 270° 1,838 · 90° 18 · 180° 12.
    OpenCV auto-applies it (decoded frames of 0.mp4 and 10.mp4 are 1920×1080 h×w). **Displayed:
    portrait 4,302 (85.9%), landscape 708.** 1080×1920: 3,425; 350 low-res clips (short side
    < 500 px), all in Index 3675–5415. PyAV reported rotation 0 for every file, so it is not usable
    for rotation.
  - **Duration:** min 1.30 · median 6.37 · mean 7.10 · p90 11.1 · max 47.73 s; total 9.89 h; declared
    frames 1,059,409.
  - **Frame rate:** average fps ≈30 for 4,686 files, ≈29 for 262, ≈24/23 for 32, ≈60/59 for 16.
    Every file has 1 audio stream.
  - **Packet-timestamp regularity** (80 clips = 50 sample + 30 random, seed 42): 55 constant
    (CV < 1%), 20 near-constant (1–10%), **5 irregular (≥ 10%)**: 3941 (max gap 333 ms), 3947, 3946,
    5451, 3939. This contradicts both the old "all VFR" and the old "0 badly VFR" claims.
  - **Hardware:** Ryzen 5 3500X 6C/6T, 23.9 GB RAM, Radeon RX 570 8 GB (driver 31.0.12027.9001), NVMe
    SSDs; D: 86 GB free.
  - **Software:** mediapipe 0.10.35 imports on Python 3.14; `vision.HolisticLandmarker` and
    `FaceLandmarker` present, `mp.solutions` absent. Not installed: torch, ffmpeg/ffprobe, conda.
  - **Web-checked:** mediapipe latest 1.1.1 (2026-10-14). torch-directml latest 0.2.5.dev240914
    (pre-release), Python 3.8–3.12 wheels only.
  - **Old outputs:** found at `D:\CSE498R\Sign_Language\CSE498R_v2\`. `D:\CSE498R\derived` (old
    features) does not exist; `Sign_Language/data/{keypoints,deduplicated}` are empty.
- Notes:
  - PyAV segfaulted (exit 139) during a long in-process packet-demux loop; it ran fine one file per
    subprocess.
  - Not re-run: pHash near-duplicates, audio content, MediaPipe coverage, signer estimate. Treat those
    old numbers as **reported**.
  - Full SHA-256 of all 5,010 files is deferred to the scale-up stage.

## 2026-09-27 — Repository — Real-folder verification + worktree removal (Session 1)
- Setup: `git rev-parse`, `git worktree list`, `git status`, `git diff --cached -M --name-status`,
  `find`, `grep` in `C:/Workspace/NSU/sign_avatar_cse498r` on branch `main`.
- Metric(s) / checks: session location; dataset files unchanged; analyses cleaned (D3); references to
  the old worktree; worktree removal.
- Result: Session ran in the real folder (`.git` is the main git dir). Dataset: 53 files are 100%
  renames (3 sheets + 50 videos), `videos.txt` deleted, `dataset/README.md` added. Analyses 01–07 were
  edited to remove the medical/dialect context (similarity 87–99%); 08 is a 100% rename. Remaining
  medical/dialect mentions are paper findings, except two "Medical" table rows in 07 (flagged, E3).
  No symlinks, and no project file depends on the worktree. Worktree folder was already empty; its
  branch had no commits beyond `main`. `git worktree prune -v` removed the stale metadata;
  `git worktree list` now shows only the real folder. `rmdir` of the empty folder failed ("Device or
  resource busy").
- Notes: The empty folder can be deleted once the process holding it (likely the old Claude session)
  is closed.

## 2026-09-27 — Repository — Bootstrap reorganization check
- Setup: `git status` / `find` on branch `claude/bangla-sign-avatar-setup-699b03` after the `git mv`
  moves; spreadsheets read with Python's standard library (zipfile + XML).
- Metric(s) / checks: every moved file shows as a rename; file counts per folder; no leftover files in
  the old folders; sheet row counts and video ↔ Index alignment.
- Result: 70 files were moved (6 PDFs + notice README, 8 analyses, reading form, 3 sheets, 50 videos +
  `videos.txt`). 69 are byte-identical renames; the only content edit was the reading form (3 lines
  removed, ADR-0003). The 17 `templates/` files were deleted (git shows one of them as "renamed" to
  `session_protocol.md` only because the content is similar).
  `FinalSheet.xlsx` 3,491 rows; `FinalSheet2.xlsx` 5,010 rows (superset); all 50 videos match an Index
  in `FinalSheet2.xlsx`.
- Notes: The first `git mv` failed with "Permission denied" because the shell's working directory was
  inside the folder being moved. Retrying from the repo root worked.


---

## 2026-11-11 — versions copy/inventory verification ও runtime blocker

- Setup (measured): PowerShell/Robocopy; approved exact file list; প্রতিটি real copy-এর আগে fresh `robocopy /L`; existing destination overwrite নয়। কোনো Python training/evaluation চালানো হয়নি।
- Gate 4 copy snapshot (measured):
  - pilot50: 205 files, 287,080,095 bytes, 12 checkpoints।
  - k400: 1,694 files, 620,021,009 bytes, 18 checkpoints।
  - মোট: 1,899 files, 907,101,104 bytes; 28 real-copy jobs; Robocopy failed count 0।
- SHA-256 (measured): source/copy সব 1,899 file identical; required 30 `.pt` + 12 `metrics.json`/`run.json` = 42 critical file approved source hashes-সহ মেলে। Missing/extra path 0; byte/count mismatch 0। এটি copy-integrity result, model-quality result নয়।
- STATE.json (measured): source ও copy 3,057 bytes; SHA-256 `8d6603c85f8ced36ce2b5a4ffa8fe7a91549cae721ae302bef130d7a5be22768`। Historical OUTPUT_HASHES row 2,869 bytes / `759f3cbfc47dcd0921ac97b620e552681167502bddb609a7aa3ca53a78447496`; পরিচিত finish-event issue অপরিবর্তিত রাখা হয়েছে।
- Scope checks (measured): overview-তে 7 generated skeleton MP4, raw-video directory 0, excluded engineering-run directory 0; k600 folder/config তৈরি হয়নি। Raw videos read/copied হয়নি।
- Gate 5 documentation (measured): পাঁচটি নতুন Markdown file; preview করা text-এর সঙ্গে exact UTF-8 readback মেলে, local Markdown links আছে। তখন overview total 1,904 files / 907,131,074 bytes। নতুন পাঁচটি doc Gate 4-এর data snapshot-এর বাইরে।
- Baseline attempt (observed failure): `uv run pytest -q` প্রথমে uv cache initialization-এ os error 183 দিয়েছে। Persistent cache বন্ধ করার পর interpreter query-তে:

```text
error: Failed to query Python interpreter
  Caused by: Access is denied. (os error 5)
```

- কোনো pytest collection/test result পাওয়া যায়নি। New tests, config-hash runtime regression, real checkpoint compatibility, pilot regression, k400 local demo এবং viewer: **not run**। Owner PC outputs এখনো পাওয়া যায়নি; পুরোনো 210-pass record নতুন validation নয়।
- No new metric score, human review বা expert validation দাবি করা হয়নি; saved historical results পুনরায় evaluate করা হয়নি। Copy reports ও পূর্ণ SHA-256 CSV এই chat-এ দেখানো হয়েছে; version documentation-এ snapshot/provenance লেখা আছে।


---

## 2026-11-11 — Gate 7: saved demo artifacts ও browser যাচাই

- Assistant Python/pytest/demo execution: **not run**। PC command transcript ও pytest summary পাওয়া যায়নি।
- Observed artifacts: `%TEMP%/bdsl_gate2_1d43f0f934ff467c8ff1e571022ea1f0/`-এ pilot50/demo_20261111T103545Z এবং k400/demo_20261111T103717Z; প্রতিটিতে 5টি output file। কে/কোন exact terminal command চালিয়েছে তা independently জানা নেই।
- Saved logs: দুইটিতেই seed 42 ও unknown_tokens=[]। Pilot “আমি স্কুল যাই”: Model B 91 frames, B1 train Index 3225। k400 validation Index 912 “আমার নানা অনেক ভালো”: Model B 135 frames, B1 train Index 903। Logged input checks সব true; এগুলো saved-log evidence।
- Independently measured: দুইটি checkpoint ও দুইটি run.json-এর current SHA-256 saved logs-এর সঙ্গে মেলে। Pilot motion_modelB.json ও motion_B1.json পুরোনো work/demo/demo_20261022T141520Z-এর সঙ্গে byte-identical।
- Pilot regression hashes: Model B aad1ba863dafbc482fab0f8558dd57fd1859c358f647bec840dc612d6f835bfd; B1 61f8e6992ad563c974a75f765bbcff6a9e089387e2181b6ffb952763dbdb1107।
- Browser measured: read-only Node helper দিয়ে শুধু viewer, original VRM ও saved generated outputs localhost-এ serve করা হয়েছে। /gate7/pilot50/ ও /gate7/k400/ alias-এ দুই-panel avatar এবং সঠিক sentence/version-specific Model B label দেখা গেছে; model inference পুনরায় চালানো হয়নি। Helper বন্ধ করা হয়েছে; alias URLs স্থায়ী নয়।
- Viewer limitation: k400 page-এর static description-এ “50 pilot clips” এবং canvas subtitle-এ “pilot model” এখনও লেখা আছে। Dynamic Model B label-এ kaggle400/320 training clips আছে। Gate 7-এ code edit করা হয়নি; caption correction একটি proposal।
- Gate 7 acceptance pending: owner-এর pytest output ও terminal transcripts দরকার। CLI acceptance, complete test suite ও config-hash runtime test: **not run by assistant / result unknown**। BdSL correctness বা expert validation দাবি নয়।


---

## 2026-11-11 — Canonical migration checks (runtime not run)

- Move dry run: every approved move previewed with Move-Item -WhatIf; absolute paths checked inside project; protected data/video/upload paths excluded; collisions/source changes refused।
- Measured real moves: 1,388 files, 1,227,494,033 bytes; every move hashed before/after with Get-FileHash SHA-256; mismatch 0। Immediate critical-file subset 85।
- After authorized code/doc edits: 127 unique .pt/metrics.json/run.json files covered by 146 plan references; Get-FileHash mismatch 0। No checkpoint, saved run/env metadata, standardizer, vocab, manifest or final-test lock edited।
- Measured pending duplicates: all 2,053 reviewed source/retained pairs still exist and match planned SHA-256; deletion count 0। Full artifact/move coverage check found no issue; one differing corpus preserved under versions/k400/provenance/variants/।
- Static checks: 17 relocated notebooks parse as JSON; cell counts/execution_count/saved outputs unchanged from Git HEAD; notebooks not executed। node --check viewer.js passed; PowerShell AST parsing passed without executing the helper; git diff --check passed। Five changed YAML layers retain identical non-path source settings after applying the hash function's exclusions; actual config-hash tests **not run**।
- Snapshot after code/docs: versions/pilot50 = 762 files / 1,210,492,164 bytes; versions/k400 = 2,513 files / 875,520,399 bytes; shared = 9 files / 46,945,322 bytes। No raw-video directories in versions; k600 absent।
- New routing/metadata-video separation/notebook syntax tests written. Python/pytest, local inference, model regression and post-migration viewer: **not run by assistant**। No new research metric or expert validation।
- Evidence folder: C:/Users/User/AppData/Local/Temp/bdsl_restructure_plan_5e02d2e6-9d35-4997-b40e-e4206df30025/execution_1648dc03bc5f4f48857f621630f95f58/ (moves_verified.csv, post_migration_verification.json, critical_sha256_after_edits.csv)।


---

## 2026-11-11 — Owner PC pytest failure report and test-path correction

- Owner-provided result: uv run pytest -q → 5 failed, 203 passed, 3 skipped in 53.55s. This is the owner's PC output, not assistant execution.
- Failures: test_committed_glosses_match_a_fresh_run; test_ten_notebooks_exist; test_powershell_script_is_ascii_and_never_pushes; test_child_pythons_never_inherit_the_jupyter_plot_backend; test_notebook_07_stops_before_freeze_and_test_when_sacrebleu_is_missing. All stopped on old kaggle/ locations or an empty notebook list.
- Correction: test_k400_misc.py now uses versions/k400/ and canonical pilot annotations; test_k400_split.py uses shared/dataset_index and canonical k400 manifests. The PowerShell contract now checks the approved validation-only helper instead of requiring obsolete video-copy flags. No test was removed or disabled.
- Static inspection: all referenced canonical files exist; 10 k400 notebooks and 19 helper Python files are discoverable; helper is ASCII; scoped git diff --check clean. The two preserved corpus files differ only by CRLF/LF; each has 1,398 unique words.
- Retest after correction: **not run by assistant**. Owner must rerun the full suite; collection count may change when formerly empty parameter lists resolve. No source/model/data changes, duplicate removal, dependency changes or git mutations.


---

## 2026-11-11 — Owner PC full pytest retest passed

Owner supplied the terminal result for uv run pytest -q: 238 passed in 46.03s. No failures or skips were reported. The earlier stale-test-path failures are resolved in this reported run. Execution was on the owner's PC; the assistant did not run Python.

Real-checkpoint pilot50/k400 demos, pilot motion regression and post-migration avatar viewers remain pending. This test result is engineering validation, not a new research metric or BdSL validation. Duplicate removal remains gated on demo acceptance.


---

## 2026-11-11 — Owner pilot validation artifacts and cleanup preflight

- Owner supplied pilot50 demo log created 20261111T150500Z: sentence "আমি স্কুল যাই", seed 42, Model B 91 frames, B1 train Index 3225 / 79 frames, unknown_tokens=[], all logged hash checks true.
- Independently inspected versions/pilot50/demo_validation/demo_20261111T150500Z/: all five expected outputs exist. Both motion JSONs are byte-identical to versions/pilot50/demo/demo_20261022T141520Z/. Model B SHA-256 aad1ba863dafbc482fab0f8558dd57fd1859c358f647bec840dc612d6f835bfd; B1 61f8e6992ad563c974a75f765bbcff6a9e089387e2181b6ffb952763dbdb1107.
- Read-only cleanup preflight: all 2,053 approved source/retained pairs still match planned SHA-256; 911,823,762 source bytes; issue count 0; deletion count 0.
- No new post-migration k400 demo was found. Assistant Python/demo execution remains not run; awaiting owner PC validation Index 912 demo. Viewer acceptance is not inferred from the JSON/hash checks. No BdSL-quality claim.


---

## 2026-11-11 — k400 acceptance and reviewed duplicate cleanup completed

- Owner PC supplied k400 demo log created 20261111T151556Z: validation Index 912, sentence "আমার নানা অনেক ভালো", seed 42, Model B 135 frames, B1 train Index 903 / 122 frames, unknown_tokens=[], all 12 logged input checks true. Canonical input_paths point to versions/k400/.
- Independent file checks: both versions' five expected demo outputs exist; checkpoint/run.json/VRM SHA-256 match their saved logs. k400 motion hashes: modelB d861efefedd1bb4ad646c98ef1ad2ca23d43ecb62a5a7578efbaddb9dbd74221; B1 a10775e2e0aa258007fe2b2b6a66aea88c1eb17505f91634606c2bd9e0eb7d8a. Pilot regression remains byte-identical to reference.
- Browser observed both new canonical validation URLs loading the two avatars, correct sentences/version labels and shared VRM. Reused the already-running localhost server; no Python was launched by the assistant. This is engineering/rendering validation, not expert/BdSL validation.
- Cleanup authorization: owner requested k400 demo followed by duplicate cleanup. All 2,053 reviewed pairs were revalidated, absolute paths/reparse ancestors/protected roots checked, and every removal previewed with -WhatIf. Only listed redundant files were removed after their canonical copy matched SHA-256/size.
- Measured removal: 2,053 files / 911,823,762 logical bytes. Post-removal SHA-256 verifies 1,931 unique retained files; Get-FileHash verifies all 127 unique checkpoints/metrics/run JSON; mismatch 0. No unexpected missing/added files or retained size changes.
- Scoped inventory immediately around removal (excluding protected raw data/upload, git/env/Python caches): 5,467 files / 3,069,639,580 bytes → 3,414 files / 2,157,815,818 bytes. Differences exactly match the approved removals. Later documentation/memory edits change text-byte totals only.
- Empty directories: 194 removed non-recursively, each verified empty and previewed; raw-video parents untouched. Root work/ and notebooks/ no longer exist. Legacy kaggle/src may retain ignored Python caches; no unreviewed cache files were deleted.
- After final version-doc edits: pilot50 766 files / 1,211,747,819 bytes; k400 2,518 files / 877,158,767 bytes; shared 9 files / 46,945,322 bytes. Raw upload ZIP size/mtime unchanged (ZIP content hash was not reread). Corpus line-ending variant retained; k600 folder/config absent.
- Owner full pytest result remains 238 passed in 46.03s from before cleanup. Post-cleanup full pytest/inference by assistant: not run. Data-path/hash coverage and browser observations are recorded separately; no new research metrics, retraining or final-test rerun.
- Evidence: C:/Users/User/AppData/Local/Temp/bdsl_restructure_plan_5e02d2e6-9d35-4997-b40e-e4206df30025/cleanup_2d34252e95db4c4a891551124e0d0765/ (validated_pairs.csv, removed_verified.csv, post_removal_inventory_verification.json, critical_sha256_after_removal.csv, empty_directory_summary.json, final_folder_snapshot.json).

## 2026-11-28 - Revised 65-page CSE498R report verification

- Report-only task; actual original DOCX formatting inspected. Original styles: 53/53 byte-canonical
  definitions retained; docDefaults and Letter/one-inch geometry match. No red placeholder runs or
  nonblack table text remain. Manuscript characters supported by bundled Times New Roman.
- PDF: 65 pages; all rendered/reviewed; zero measured text characters outside intended margins.
  Five chapters, 21 figures, 18 tables, 17 references. No appendix/abbreviations pages added.
- TeX: 13 files, references/cites/inputs/environments/braces PASS. Independent static audit of
  18 longtables and three equations found no material compilation blocker. xcolor explicitly loaded.
- Saved image evidence: 15/15 source/included SHA-256 checks PASS (eight original plots, five saved
  video frame plates, two preparation previews). Frames decoded without generating new model output.
- Archive: 100 files, main.tex at root; CRC and every manifest-listed payload SHA-256 PASS.
- Actual limitations: built-in compiler request failed; offline TeX bundle unavailable. Word COM
  export 80070520. No successful XeLaTeX/Word rendering or cross-renderer identity is claimed.
  The separately typeset PDF's 65-page count is verified; Overleaf pagination may differ.
- No package installation, model download, ML training/inference/final evaluation, Git mutation or
  raw-data change. Only report generation and saved-evidence inspection. Registry documentation_only
  row REPORT_CSE498R_REV2_20261128. Full command/results ledger in
  agent_docs/inspection_logs/2026-11-28_report_revision_commands.md.

## 2026-11-28 - Front-matter and actual VRM report verification

- Latest uploaded template retrieved, 39,491 bytes; SHA-256
  3fa0d0ecf193001279890d9275496547ae50dc61abf9a9a8b2cfcbfd4825b774 matches retained original.
- Original front paragraph sequence, blank lines, sizes and alignment inspected. Cover IDs now
  aligned; approval centred 14-point signature blocks; declaration 14-point justified body and
  original signature order. All front content fits its page. Native reference styles: 53/53 retained;
  placeholder author tabs fixed. Native Word rendering unavailable, reference not delivered.
- Browser: actual VRM rendered five saved k400 exports at three frames each. Fifteen PNG/JSON
  capture pairs saved in versions/report_captures/2026-11-28/. Source motion/VRM/viewer hashes
  retained; capture/source hashes PASS. No new ML predictions or frozen test scores computed.
- PDF: 68 pages; 22 figures, 19 tables, 17 references. Every page rendered and visually inspected.
  Missing refs/cites/inputs/markers, unbalanced TeX braces/environments and text overflow: all 0.
- Source images bounded to 535pt height with preserved aspect ratio. Original eight plots retained.
  ZIP: 124 files, CRC and every payload SHA-256 PASS. main.tex at root; no raw videos/features/models.
- Failures accurately retained: HTTP304 fixed by report-only no-cache server; native Word launch
  approval timeout; built-in compiler request failed/no offline TeX bundle; materialization helper
  network failed before file placement. Latest template obtained through browser inbound download
  and identity helper applied successfully. No install/model download/Git mutation.
- Full ledger: agent_docs/inspection_logs/2026-11-28_report_actual_vrm_commands.md.

## 2026-11-29 - Morning recovery final handoff

- Actual owner overnight evidence: 310 pytest tests PASS in 49.60s; no repeated agent Python test
  success is claimed. Feature audit PASS for 1,103 saved files / 128,528 frames; 2,353 remain.
- Final start_full_v1_background.ps1 -DryRun: PASS, no process started. Parser.ParseFile for six
  recovery/operator/export scripts: PASS. status_full_v1.ps1 confirms no active recorded background
  job, no final verification.json and no DATA_FREEZE.json for the interrupted current run.
- export_full_code_bundle.ps1: all 144 payload hashes PASS. Final ZIP 433,964 bytes,
  BDSL_FULL_V1_CODE_NOTEBOOKS_20261129T082854996.zip; SHA-256
  492975808edf641ce47d1a2cd2becf9b5429e1b281c1faca8bba5645de70efd9.
- git rev-parse HEAD returned 2c20c428129d7c59f673074466242eaf5377143e. Registry append/Import-Csv:
  12 rows, two new engineering-only records; no new training/checkpoint/final-test metric.
- Full command/result ledger: agent_docs/inspection_logs/2026-11-29_overnight_recovery.md.

## 2026-11-29 Session 38 Fix hidden older operator and duplicate execution

- Actual newer 08:41 PID 5072 final report FAIL: extract_full exit 2, WinError 32 on generated
  intermediate. Older 08:37 PID 11216 remains active extract_full; 310 tests PASS in 52.52s.
- Get-Process plus saved live states identified concurrent operators; CIM process query denied,
  no bypass. Exact Windows handle owner unmeasured. Active worker progress preserved.
- Seven PowerShell regression scenarios PASS; final parser checks for seven scripts PASS.
  Actual launcher DryRun rejects PID 11216 before Start-Process; no duplicate job started.
- Corrected watch -Once: process True, active_jobs 1; selected older live operator. Independent
  integrity audit: 1,326 files / 162,463 frames PASS, four extraction code identities unchanged.
- New source ZIP: all 150 payload hashes PASS, 498,645 bytes; SHA-256
  4dcdc0fb12b228c4cbaee31c681b67e09cc836c29d0d950c792a0c2099682938.
  Existing downloadable ZIP identity updated to version 1, successful size/name verified.
- Initial metadata helper used relative path and failed validation; repeated with absolute path,
  without repeating the successful replacement. No feature/data/weights upload or final scoring.
- Registry now 16 rows, four new engineering/documentation records. Full command/result ledger:
  agent_docs/inspection_logs/2026-11-29_monitor_duplicate_fix.md.

## 2026-11-29 12:55 Asia Dhaka Read only extraction checkpoint

Ran tools/status_full_v1.ps1 and selected current fields: at 2026-11-29T06:55:24.4307902Z,
3,110 saved files/3,456 expected, 346 remaining, one validated active operator PID 11216,
extract_full, operator/20261129T083704617. No final report, data freeze or P15 package yet.
File count is progress only; full acceptance remains pending. No new training/evaluation run,
source/config change, duplicate launch, upload or install. Updated progress/current task.

## 2026-11-29 13:24 Session 39 Local preparation and package acceptance PASS

- Actual operator/20261129T083704617 final verification.json PASS at 13:24:50 local. Extraction
  3,456/3,456 PASS, failed_this_call empty; QC/data freeze/train-only preprocess/package/verify-package
  all exit 0. All four protected input hashes unchanged; training/final test/upload NOT_RUN.
- Verified package: 3,491 payload files, 230,060,873 bytes, all ten notebook names present.
- Built local upload ZIP using .NET ZipFile; every manifest-listed archive payload path/bytes/SHA-256
  and the manifest itself verified, no extras. ZIP 231,451,368 bytes; SHA-256
  c993203f95509a1a530c7e83cb208906b8c6b9253c5b6513ac9de075a2ffcf34.
- Registry engineering acceptance appended; no learned model metric. Complete ledger:
  agent_docs/inspection_logs/2026-11-29_full_package_complete.md.
- Next user action: private Kaggle dataset upload and 00 preflight; current cloud environment/quota
  and model outcomes remain unmeasured. No install/download/upload/commit/push performed here.

## 2026-11-29 21:09 Session 40 Reversible work cleanup

- Read-only inventory/dependency references and actual no-active-operator/package PASS checked.
  rg unavailable; PowerShell enumeration used. Five permission-denied pytest_tmp folders left;
  no reparse traversal, ACL changes, escalation or deletion.
- quarantine_work_junk.ps1 parser/dry run PASS: 237 groups, 1,554 files, 90,207,488 bytes selected.
- -Apply: all 237 groups moved, every moved SHA-256 PASS, zero move failures/deletions. Exact
  records under work/cleanup_records/20261129T210831882; junk batch same timestamp.
- Eight protected hashes unchanged during moves, all 3,491 kept package payload hashes PASS.
  Retained latest code ZIP receipt/hash PASS; optional RESTORE.ps1 parser PASS, not executed.
- Extra paired artifact check: 13/14 hashes match; old verification_report.json digest is stale
  from a report edit on 2026-11-28 23:56 predating cleanup (manifest 11:13). Report not rewritten
  or moved. Canonical XLSX and actual upload package hashes PASS; no forced manifest repair.
- Registry now 18 rows, new maintenance-only entry; no model score or test-set execution.
  Complete ledger agent_docs/inspection_logs/2026-11-29_work_cleanup.md. ADR-0048 cleanup scope.

## 2026-11-29 Session 41 Kaggle pinned source ZIP transport recovery

- Owner traceback is before training: source_snapshot.zip fails path/size/hash predicate. Local
  archive 409,093 bytes, SHA-256 9aead4fea7ae1e1c4281f38ac22d00333447fc6534ace9cee23767788a7ef2aa,
  matches upload manifest and receipt. Full upload ZIP hash unchanged. Exact remote condition UNKNOWN.
- Built code-only supplement and ten repaired notebook wrappers without changing original package,
  model source, frozen splits/features or final-once flags. Original integrity checks stay enabled.
- Fourteen local stdlib transport tests PASS; all ten notebook JSON structures/code compile PASS.
  Full nbformat validation unavailable (module not bundled), not claimed. No installation or training.
- Recovery ZIP CRC/payload hashes PASS, 449,726 bytes, SHA-256
  fd54307e82138c8c5a98e27273a80cf0821ed11dcf0404165ef8fe74fc5d443c. Encoded original code input
  545,460 bytes. Saved download identity and metadata helper PASS; no features uploaded to delivery.
- Registry now 19 engineering/documentation/model ledger rows; no new learned model metric.
  Full command/result ledger agent_docs/inspection_logs/2026-11-29_kaggle_transport_repair.md.
- Next owner step: private code-recovery dataset plus original features, import repaired 00 and run.
  Actual Kaggle retry/preflight/training/final evaluation remain NOT_RUN here.
