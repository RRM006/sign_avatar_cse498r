# Dataset Work Log

## 2026-12-17 - Lab PC inputs from the videos and FinalSheet2 only (read-only)

- Read only: `FinalSheet2.xlsx` (SHA-256 still 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c;
  its Index/Names were read to make the Model A input sentences in scratch workspaces; never written).
- Read only: all 5,010 videos of `SIGN_LANGUAGE_DATA/` hashed (SHA-256) and test-opened once for the
  fresh-split check (275 s, 3,456 different recordings), and 40 videos through MediaPipe for the
  engineering subset (plus header-only duration reads to choose them). Reference videos 2879 and 192
  were streamed by the local app check. All outputs in scratch folders outside the project.
- Read only: `dataset/pilot50_v1/pilot50_manifest.csv` and the 50 file names in `videos/` (with the
  kaggle400 subset manifest) to build `bdsl_avatar_lab/config/prior_exposure.yaml` (485 Index numbers).
- Moved within the Lab PC folder (no dataset source touched): its copies of the November derived files
  (paired workbook, paired_split, review sample, research reference) went to
  `bdsl_avatar_lab/old_unused_files/`; the originals in `work/paired_dataset/` and `versions/full_v1/`
  are unchanged. No video was copied, moved or changed.

## 2026-12-16 - Lab PC workflow checks (read-only)

- Read only: the real video folder counted by name (5,010 of 5,010; names 0-332 and 784-5460; 71,206,505,652
  bytes, all lower-case `.mp4`); `FinalSheet2.xlsx` original, the copy in the video folder and the Lab
  PC copy all have SHA-256 15348b36...ad64c. 40 videos went through MediaPipe for the engineering
  subset, and the app streamed reference videos in a local browser check (not saved). Outputs in
  scratch folders outside the project. No video was copied, moved or changed.
## 2026-12-15 - 40-video read-only engineering check for the Lab PC folder

- Read only: 40 raw videos from `dataset/initial_dataset/SIGN_LANGUAGE_DATA/` (`prepare --subset 40`),
  outputs in a temporary scratch workspace outside the project. 40/40 byte-identical to the Windows
  list; 40/40 same frame counts and coverage as the Windows features. No video was copied, moved or
  changed. The app showed validation video Index 2601 as a reference in a local browser check (not saved).
- Hashes rechecked: FinalSheet2.xlsx original and lab_pc copy both
  15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c; paired workbook original and
  copy both 5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15. Source unchanged.

## 2026-12-14 - Lab PC folder: metadata copies and a 30-video read-only check

- Copied (not moved) into `lab_pc/data/metadata/`: FinalSheet2.xlsx, FinalSheet2_paired.xlsx,
  paired_split.csv, manual_review_sample.csv. Copied into `lab_pc/data/reference_windows/` ten saved
  Windows reference files (split, manifest, feature index, data freeze, split/QC/preprocess reports,
  paired manifest, coverage, segment candidates). No feature arrays, videos, raw images or face mesh
  were copied. Both folders are ignored by `lab_pc/.gitignore`.
- Read only: 30 raw videos from `dataset/initial_dataset/SIGN_LANGUAGE_DATA/` for the subset
  engineering check (30/30 byte-identical to the Windows list; 5,010 numbered .mp4 files counted).
  A 12-video hand-absence spot check is recorded in LPD-03. No video was copied, moved or changed.
  The temporary subset workspace was removed afterwards.
- Hashes rechecked at session close: FinalSheet2.xlsx original and copy both
  15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c; paired workbook original and
  copy both 5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15. Source unchanged.
- On the Lab PC the raw videos are already present; their folder is set in
  `lab_pc/config/lab_pc.yaml` (`dataset.video_dir`). No dataset step has run there yet.

## 2026-11-28 - Consolidated planning review bundle

- Copied existing derived paired artifacts into an ignored local review bundle with proposal 06.
  No source workbook/video copy, raw image/face mesh or model checkpoint included.
- Rehashed original FinalSheet2.xlsx, paired workbook and historical test lock; each matched its
  saved expected SHA-256. Original source hash remains
  15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
- All review ZIP payloads verified against its manifest. Source videos were not opened/probed/
  copied/rehashed. Actual human review, full extraction and new training remain NOT_PERFORMED.
- Commands/results: consolidated section of agent_docs/inspection_logs/2026-11-28_phase2_followups_commands.md.

## 2026-11-28 - Saved duration audit for Phase 2 length discussion

- Task: Inspect saved manifest durations to inform the next discussion after avatar choice ADR-0040.
- Read: shared/dataset_index/manifests/manifest_v1.csv only, plus source/config padding and caps.
  No workbook/raw video opened, decoded, copied, re-probed or rehashed. No data artifact changed.
- MEASURED from saved metadata: 5,010 rows; min/median/max 1.300/6.3515/47.731s; over 20/24/30s
  counts 24/10/2. Distinct stored-video-hash pool 3,456; min/median/max 1.300/6.654/47.731s;
  over 20/24/30s counts 16/7/1. Video-hash count is not unique sentence count.
- MEASURED code/config: existing 15fps grid, base/k400 generation caps 300/360 frames (20/24s),
  actual-length padded training batches. Historical cap-hit impact and full feature counts UNKNOWN.
- Discussed proposal: retain full sentence pairs with length-aware batching, or separately aligned
  segmentation. No policy selected from avatar approval; no new features/training/evaluation.
- Commands/results: agent_docs/inspection_logs/2026-11-28_avatar_length_commands.md.

## 2026-11-28 - Owner-authorised synthetic paired dataset

- Task: Create synthetic Bangla inputs from unique Names without changing source gloss/video files.
- Owner's latest rule: no blanks or invented content; expanded grammar corrections versus retained
  same_as_gloss phrases. This supersedes the interim blank preference (ADR-0035).
- Created: ignored work/paired_dataset/FinalSheet2_paired.xlsx/CSV, draft split, random review sample,
  complete same-as-gloss review list, provenance and independent saved-file verification.
- MEASURED: 5,010 rows; 3,378 normalized glosses; expanded 1,548; same_as_gloss 3,462; blanks 0.
  Train/val/test = 4,051/583/376. Known duplicates/blocks and identical inputs stay split-disjoint;
  unknown shared segments/signers remain limitations. Stored video hashes used, not refreshed.
- Source workbook SHA-256 unchanged:
  15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
  Historical final-test lock unchanged. No raw video payload decoded or copied in this step.
- Checks: independent saved-XLSX/CSV/ID/type checks PASS after correcting CSV whitespace quoting.
  Previewed every workbook sheet. No video/human/expert review or model metric is claimed.
- Commands/results: agent_docs/inspection_logs/2026-11-28_paired_dataset_commands.md.
- Next: continue Phase 2 model discussion; later approved loader/QC/training work remains pending.

## 2026-11-28 - Phase 0 read-only workbook and filename inspection

- Task: Verify the schema/ID mapping while recording the owner's real-gloss source amendment.
- Inspected: FinalSheet2.xlsx via .NET ZIP/XML; SIGN_LANGUAGE_DATA filename/size listing only;
  saved shared/dataset_index manifest/split metadata and CSVs. No video payload decoded or rehashed.
- MEASURED: 5,010 rows, 5,010 unique Index values, zero empty Names, 5,010 MP4 files totaling
  71,206,505,652 bytes; zero missing or extra IDs. Named headers Names/Index plus a blank third header.
- Workbook SHA-256 before/after: 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c;
  unchanged. Saved manifest/split hashes match their metadata; stored video hashes were not refreshed.
- Owner decision: Names/Index is the real dataset gloss source across all subsets (ADR-0032).
  Independent expert validation is not claimed; historical G0/mock artifacts stay unchanged.
- Changed: Documentation/tracking only, including this log and the two dataset README amendments.
  Dataset workbook, videos and existing annotation/feature/model artifacts changed: none.
- Exact commands and actual results: agent_docs/inspection_logs/2026-11-28_phase0_commands.md.

## 2026-09-28

- Computer: Desktop
- Task: Inspect and document the verified `dataset/initial_dataset/` layout and safe dataset-handling protocol.
- Files/folders inspected: `dataset/initial_dataset/`; `videos/`; `superseded/FinalSheet.xlsx`; `SIGN_LANGUAGE_DATA/` including `SESSION_LOG.md`; `FinalSheet2.xlsx`; `FinalSheet_DuplicateGroups.xlsx`; `dataset/README.md`; `.gitignore`; Git status and index.
- Action performed: Read-only inventory and workbook inspection; compared video filename IDs with `FinalSheet2.xlsx`; created `README.md` and this work-log entry. Video payloads were not opened or changed.
- Files changed: `dataset/initial_dataset/README.md`; `dataset/initial_dataset/DATASET_WORK_LOG.md`.
- Dataset files changed: None.
- Result: Verified 50 sample MP4s and 5,010 full-set MP4s. All sample IDs occur in the current sheet, and the full-set ID set exactly matches its 5,010 unique `Index` values. The full set is ignored by the existing Git rule.
- Errors/warnings: Neither target documentation file existed before this entry. The spreadsheet's unnamed third column has no values; its purpose is unknown. No errors encountered.
- Next step: Read this README before future dataset work and log each meaningful dataset operation.

## 2026-10-21

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Read-only re-audit of dataset claims for the Session 2 design plan.
- Files/folders inspected:
  - `FinalSheet2.xlsx`;
  - `SIGN_LANGUAGE_DATA/` (file sizes; container headers of all 5,010 MP4s; SHA-256 of about 80 files;
    packet timestamps of 80 files; 3 single decoded frames);
  - `videos/` (SHA-256 of all 50).
  - Also the old CSVs in `D:\CSE498R\Sign_Language\CSE498R_v2\Sign_Language\outputs\`.
- Action performed: Read-only measurements with temporary scripts outside the repo (session scratchpad).
  No dataset file was opened for writing.
- Files changed: This log entry only (written at end of session).
- Dataset files changed: None.
- Result: See `agent_docs/test_log.md` (2026-10-21). In short:
  - ID set == sheet; 50 samples identical to the full-set copies; old exact-duplicate CSV consistent
    (25/25 groups re-hashed identical); 3,456 unique videos.
  - Rotation flags on 1,868 files; 85.9% portrait when displayed.
  - 5/80 clips have irregular timestamps.
- Errors/warnings: PyAV 17.1 segfaulted in a long in-process demux loop (no data affected); PyAV does
  not report the rotation flag, OpenCV does.
- Next step: Pilot selection/copying only after the owner's go (`agent_docs/open_questions.md` F3).

## 2026-10-22

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Read-only checks for the Phase 1 design review (Session 3).
- Files/folders inspected:
  - `FinalSheet2.xlsx` (sentence/token statistics);
  - `SIGN_LANGUAGE_DATA/` (listing, byte total, SHA-256 of its `FinalSheet2.xlsx` copy);
  - `SIGN_LANGUAGE_DATA/{3456,3457,3458,5096,5100,5102}.mp4` (SHA-256; every frame decoded read-only
    for a difference profile; one 3×8 contact sheet written to the session scratchpad, outside the
    repo);
  - `videos/*.mp4` (header metadata only).
- Action performed: Read-only, with temporary scripts in the session scratchpad. No dataset file was
  opened for writing.
- Files changed: This log entry only.
- Dataset files changed: None.
- Result: see `agent_docs/test_log.md` (2026-10-22). In short:
  - the sheet copy inside `SIGN_LANGUAGE_DATA/` is identical;
  - the colour-cluster clips are 3 exact pairs, and the 3 unique clips share their first ~70% of
    frames;
  - 3,379 unique sentences with the session normaliser.
- Errors/warnings: None.
- Next step: Day 1 Step 1 (environment + config) on the owner's go; no dataset files are touched in
  that step except reading 2 sample clips for the rotation test.

## 2026-10-22 (Day 1 Step 1)

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Environment check — OpenCV rotation test and MediaPipe smoke test.
- Files/folders inspected: `videos/0.mp4` and `videos/2.mp4` (frames decoded read-only; `0.mp4`
  also used for the MediaPipe check and benchmark).
- Action performed: Read-only, via `notebooks/00_env_check.ipynb` (`src/bdsl/env.py`).
- Files changed: This log entry only.
- Dataset files changed: None. SHA-256 before = after (0.mp4 ed3713970f46…1bb6; 2.mp4
  111ece319ea3…1569).
- Result: rotation handled correctly (0.mp4 270° → portrait; 2.mp4 unchanged). See
  `agent_docs/test_log.md` (Day 1 Step 1).
- Errors/warnings: None.
- Next step: Day 1 Step 2 (manifest, split S1 v0, pilot50_v1) on the owner's go.

## 2026-10-22 (Day 1 Step 2)

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Manifest v1, leakage groups, split S1 v0, pilot50_v1 selection and copy (owner-approved plan;
  pilot list option B approved by the owner).
- Files/folders inspected: `FinalSheet2.xlsx`; all 5,010 `SIGN_LANGUAGE_DATA/*.mp4` (full SHA-256,
  OpenCV header + first frame, read-only).
- Action performed: `uv run python -m bdsl.cli manifest | split | pilot-select | pilot-copy --confirm`.
  50 clips **copied** (temp file + rename) to `dataset/pilot50_v1/videos/` (gitignored, ADR-0017).
- Files changed: new `dataset/pilot50_v1/{videos/ (50 copies), pilot50_manifest.csv,
  SELECTION_PROTOCOL.md, README.md}`; this log entry. Outputs in `work/` (gitignored).
- Dataset files changed: None. Size + mtime of all 5,010 videos and the sheet SHA-256 identical
  before, after the manifest run, and after copying.
- Result: 5,010 rows, 0 decode failures, 3,456 unique SHA-256, 3,378 unique `norm_v1` sentences,
  3,376 leakage groups, 0 label conflicts; S1 v0 2,700/357/319 groups, no leakage found; pilot 40/5/5,
  50/50 copies SHA-256 identical to the sources. Details: `agent_docs/test_log.md` (2026-10-22, Day 1 Step 2) and
  `dataset/pilot50_v1/SELECTION_PROTOCOL.md`.
- Errors/warnings: None.
- Next step: Owner reviews Step 2; doc updates for the results; then Day 2 on the owner's go.

## 2026-10-22 (Day 2 Step 1)

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: MediaPipe Holistic feature extraction + QC on pilot50_v1 (owner-approved plan).
- Files/folders inspected: the 50 pilot **copies** in `dataset/pilot50_v1/videos/` (decoded read-only,
  three times: VIDEO run, IMAGE run, kill-and-resume test). The originals in `SIGN_LANGUAGE_DATA/` were
  not opened. One copy (3671) was also decoded for a smoke test before the run.
- Action performed: `uv run python -m bdsl.cli extract --data pilot50 --mode both`; kill-and-resume test
  (VIDEO mode) into `work/features_resume_test/`. Features written to `work/features/` (gitignored); no
  raw face mesh and no image data stored (checked on all 150 .npz files).
- Files changed: This log entry only.
- Dataset files changed: None. The 50 copies still match `pilot50_manifest.csv` (SHA-256); the 50
  originals' size + mtime are unchanged.
- Result: 50/50 clips per mode, 0 failures; feat_ver VIDEO `fa89892d4908`, IMAGE `395e878f9861`.
  Details in `work/features/*/qc.csv` and `work/features/compare_pilot50.json`.
- Errors/warnings: None.
- Next step: Owner chose VIDEO mode (ADR-0023). How hand sides map to the signer (mirroring) is
  open (agent_docs/open_questions.md G8). Then Day 2 Step 2 on the owner's go.

## 2026-10-22 (Day 2 Step 2)

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Gloss convention v0.1 + G0 auto-drafts for pilot50_v1 (owner-approved plan, with rule R5).
- Files/folders inspected: `FinalSheet2.xlsx` (sentence text only, for the R5 word list) and
  `dataset/pilot50_v1/pilot50_manifest.csv`. No video was opened.
- Action performed: `uv run python -m bdsl.cli gloss-draft --data pilot50` (twice, byte-identical) and
  `gloss-validate`.
- Files changed: new `annotations/{GLOSS_CONVENTION_v0.1.md, REVIEW_GUIDE.md, REVIEWERS.csv,
  pilot50_v1_gloss_v01.csv}`; this log entry.
- Dataset files changed: None (sheet and pilot manifest SHA-256 identical before and after).
- Result: 50/50 rows `auto_draft`, 0 validation problems, 0 rows usable for training until a
  registered team member reviews them.
- Errors/warnings: None.
- Next step: Owner registers reviewer code(s) in `annotations/REVIEWERS.csv` and arranges the team
  review (`annotations/REVIEW_GUIDE.md`) before Day 3.

## 2026-10-22 (Session 6 audit)

- Computer: Desktop (`DESKTOP-4NDR99B`)
- Task: Read-only audit for the pilot report and the full-dataset plan.
- Files/folders inspected:
  - `dataset/pilot50_v1/videos/` (SHA-256 of all 50 copies, compared with `pilot50_manifest.csv`);
  - `SIGN_LANGUAGE_DATA/` (listing and size only: 5,012 entries, 67 GB on disk);
  - `videos/` (file count only: 50).
- Action performed: Read-only hashing and listing. No video was opened or decoded.
- Files changed: This log entry only.
- Dataset files changed: None.
- Result: 50/50 pilot copies match their manifest. Details in `agent_docs/test_log.md` (2026-10-22,
  Audit + report generation).
- Errors/warnings: None.
- Next step: Owner reviews `research/reports/` and proposal 05; any dataset processing follows its
  approval gates.

## 2026-10-23 (kaggle400 selection, Session 8)

- Computer: Desktop files read by the AI through the desktop app link; work done in the AI's cloud workspace.
- Task: choose 400 clips for the kaggle400 experiment (owner request, chat 2026-10-23).
- Files/folders inspected: copies of `work/manifests/manifest_v1.csv` (SHA-256 `2ff133cf…`, = meta),
  `work/splits/S1_v0.csv` (`40481a5f…`, = meta), `work/pilot/pilot50_v1_selection.csv` and the 50 pilot
  feature files (`work/features/fa89892d4908/*.npz`, derived data) were copied read-only into the AI
  workspace. **No video file was opened, copied or uploaded in this step.**
- Action performed: `kaggle/src/k400_run.py select` → `kaggle/data/` manifests, SPLIT_REPORT.md,
  SPLIT_SUMMARY.png, SELECTION_META.json; `gloss` → `kaggle/processed/glosses/`.
- Files changed: the files above (new); this log entry.
- Dataset files changed: None.
- Result: 320 / 40 / 40 clips (5.94 GB of source videos per manifest_v1); leakage checks 1–7 PASS.
- Errors/warnings: None.
- Next step: the owner runs `kaggle/tools/run_local_steps.ps1`; its copy step adds its own entry below.

## 2026-10-23 (kaggle400: 400-video copy for the Kaggle experiment) <!-- k400-copy-log -->

- Computer: DESKTOP-4NDR99B
- Task: copy the 400 clips chosen for kaggle400 (owner permission in chat, 2026-10-23) into
  `kaggle/data/{train,val,test}/videos/`.
- Files/folders inspected: `SIGN_LANGUAGE_DATA/<Index>.mp4` for the 400 Index values in
  `kaggle/data/subset_manifest.csv` (read-only: SHA-256, size, modification time).
- Action performed: `kaggle/src/k400_run.py copy-videos --confirm` (temp file + rename; SHA-256 of
  source, copy and manifest_v1 compared; size and modification time of every source compared before/after).
- Files changed: `kaggle/data/` (gitignored copies, COPY_VERIFICATION.csv, subset_manifest.csv
  `sha256_copy`, SPLIT_LOCK.json, SPLIT_REPORT.md section 9); this log entry.
- Dataset files changed: None (sources unchanged: 400/400).
- Result: 400/400 copies byte-identical; 5.94 GB; videos digest
  `ec1f61a231048286…`; leakage tests PASS.
- Errors/warnings: None.
- Next step: upload the package (private Kaggle dataset) on the owner's own action.
- Re-check 2026-10-23T06:26:35+00:00 (DESKTOP-4NDR99B): copied in this run 0, already present 400; 400/400 byte-identical; sources unchanged 400/400; leakage tests PASS.
- Re-check 2026-10-23T06:35:16+00:00 (DESKTOP-4NDR99B): copied in this run 0, already present 400; 400/400 byte-identical; sources unchanged 400/400; leakage tests PASS.

## 2026-10-23 (kaggle400 upload package, Session 8 Step B)

- Computer: DESKTOP-4NDR99B (run by the owner: `kaggle/tools/run_local_steps.ps1`, run 3, 12:34 UTC+6).
- Task: build the upload file for the PRIVATE Kaggle dataset (owner permission in chat, 2026-10-23).
- Files/folders inspected: the 400 copies in `kaggle/data/{train,val,test}/videos/` (SHA-256 checked
  against `subset_manifest.csv` `sha256_copy` while packing; nothing read from `SIGN_LANGUAGE_DATA/` in
  this step).
- Action performed: `kaggle/src/k400_run.py package` from the clean local commit `933e903` (not pushed),
  then `verify-package` (every entry re-hashed).
- Files changed: new `kaggle/work/upload/bdsl-k400-933e9032.zip` (gitignored; 5,938,005,200 bytes, 535
  files: the 400 videos + manifests/report/lock + `code/`); this log entry.
- Dataset files changed: None.
- Result: package check PASS (videos: train 320 = 4,742.2 MB, val 40 = 591.3 MB, test 40 = 603.8 MB).
- Errors/warnings: None. The zip is NOT uploaded yet.
- Next step: the owner uploads the zip as a PRIVATE Kaggle dataset `bdsl-k400` (GUIDE §3); record the
  upload date and whether Kaggle unpacked the zip (open question G17) here.

## 2026-10-23 (kaggle400 upload to the PRIVATE Kaggle dataset, Session 8 Step C3)

- Computer: the owner's browser, Kaggle web upload (owner's own action, 2026-10-23, finished before 17:10 UTC+6).
- Task: upload the package as a PRIVATE Kaggle dataset (owner permission in chat, 2026-10-23; this
  experiment only; team collaborators only).
- Files/folders inspected: none on the desktop beyond reading the zip for the upload.
- Action performed: Kaggle → New Dataset → `kaggle/work/upload/bdsl-k400-933e9032.zip`; title `bdsl-k400`;
  visibility **Private**.
- Files changed: new Kaggle dataset `bdsl-k400`, Version 1; this log entry. Nothing changed on the desktop.
- Dataset files changed: None.
- Result (owner's observation on the dataset page): **Private**; Kaggle **unzipped** the archive (G17);
  Data Explorer shows `code/`, `data/` (train/val/test + manifests, report, lock, COPY_VERIFICATION.csv),
  `PACKAGE_INFO.json`, `README_UPLOAD.md`, `UPLOAD_MANIFEST.csv`; size **5.94 GB, 535 files** (= the
  package: 535 files, 5,938,005,200 bytes). Sharing with team members: not reported yet.
- Errors/warnings: None reported.
- Next step: notebook 01 on Kaggle re-hashes every uploaded file against `UPLOAD_MANIFEST.csv`.

## 2026-10-23 (kaggle400 run-1 outputs downloaded to the desktop, Session 9)

- Computer: DESKTOP-4NDR99B (owner's browser download; AI checks through the desktop link).
- Task: bring the outputs of the Kaggle run back to the desktop and keep the small results in the project.
- Files/folders inspected: `kaggle/work/downloads/run1/k400/` (2,448 output files of notebook 09, incl. the
  400 feature files `processed/features/*/*.npz` — derived data — checkpoints, predicted motion, skeleton
  videos and `motion_real.json` / `motion_B1.json` for 5 test clips).
- Action performed: helper notebook `10_pack_outputs` zipped the output of notebook 09 on Kaggle (874.6 MB);
  the owner downloaded and extracted it into `kaggle/work/downloads/run1/` (gitignored); `verify-download`
  (2,447/2,448; STATE.json explained); robocopy of the small result files into `kaggle/outputs/` and
  `kaggle/processed/qc/`, excluding `.pt`, `.npz`, `.mp4`, `motion_real.json`, `motion_B1.json`.
- Files changed: `kaggle/work/downloads/run1/` (new, gitignored); `kaggle/outputs/` (144 small result files +
  `OUTPUT_HASHES_run1.csv`); `kaggle/processed/qc/` (4 files); this log entry.
- Dataset files changed: None (no source video was read or changed in this step).
- Result: all derived data that comes from real recordings stays on the desktop; `env/mediapipe_route.json`
  (owner's Kaggle username) is kept out of Git (owner, ADR-0029).
- Errors/warnings: None.
- Next step: one local commit of the small results (owner's OK given; no push).

## 2026-11-28 - P01 protected-input hash checks only

Owner approved proposal 06/P01 (ADR-0045). Read byte SHA-256 only for the source/paired workbook
and historical split/final-test locks; all remain identical to their pre-step values, recorded in
agent_docs/P01_IMPLEMENTATION_REPORT.md. No workbook edited, raw video opened/copied/decoded/
rehashed or new feature/training/evaluation run. No source data included in the code review ZIP.
Current P01 go does not authorise a Git commit/push or infer permission from the historical entry.

## 2026-11-28 - Empty-B1 regression correction: protected hashes unchanged

Read saved owner verification and checked the four recorded byte hashes again after code/test
changes. Original/paired workbook and historical split/final-test locks match their recorded values.
No workbook contents or raw videos were processed/modified; no extraction or research test scoring.

## 2026-11-28 - P01 cumulative closure: protected inputs still unchanged

Compared current source/paired workbook and split/final-test lock byte hashes to the owner's saved
verification. All four match. Python suite and source snapshot passed on the owner PC; native/Git
checks passed separately after the wrapper warning fix. No source workbook, raw video or old lock
was edited; no new extraction/training or actual held-out research scoring.
