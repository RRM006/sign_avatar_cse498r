# Project Progress

## Lab PC folder renamed `bdsl_avatar_lab` - 2026-12-17 (later)

- Owner decisions (ADR-0055): `lab_pc/` is now `bdsl_avatar_lab/` (Lab PC path `~/bdsl_avatar_lab`);
  the old Kaggle run is kept as `kaggle400_run1_reference/`; old files wait in `old_unused_files/`;
  `README.md` is a short start page (what to do, which command, where to type it).
- Verified here (CPU): 168 tests and the environment check in the renamed folder; COPY OK.
- `docs/` cut to 5 short guides (new `APP_GUIDE.md` for Ubuntu, one-page `HOW_IT_WORKS.md`); the README
  now starts with where to type and gives the copy commands; its commands were run in a Linux-style
  shell on a fresh copy (COPY OK, all scripts parse, clear message before setup). Open: G30, G31.
- NEXT: owner copies `bdsl_avatar_lab` and the videos and follows its README at the Lab PC.

## Lab PC starts from raw videos + FinalSheet2 only - 2026-12-17

- Owner decisions (ADR-0054): FinalSheet2 `Names` is the real meaning of each video; the dataset is
  the raw videos and FinalSheet2 only; the Lab PC makes the Model A input sentences, a fresh split
  and the features itself; unneeded files go to `lab_pc/junk_lab_pc/` (to be deleted before the RA
  gets the folder).
- Built: sentence generator (`src/labpc/sentences.py`, exact port of the November rules plus unique
  sentences), the "inputs" preparation step, `config/prior_exposure.yaml`, new checks, updated guides.
- Verified here (CPU): 168 tests; the real dataset gives 3,378 different sentences and a leak-free
  split (train 3,940 / val 612 / test 458, earlier-used videos never in test); a 40-video chain and
  the app end-to-end check. Nothing ran on the Lab PC. Nothing committed.
- NEXT: owner copies `lab_pc` and the videos and follows `lab_pc/docs/MANUAL_SETUP_GUIDE.md`.

## Complete local Lab PC workflow - 2026-12-16

- Owner decisions (ADR-0053): the Lab PC is the official platform for training, evaluation, the one
  final test and results (G27, protocol unchanged); videos go into `lab_pc/data/raw_videos` (G28);
  manual steps saved as `lab_pc/docs/MANUAL_SETUP_GUIDE.md` (G29).
- Fixed the video-name check (Index 0-332 and 784-5460); added a spreadsheet hash check, a second
  final-test record, the app's Study results view, `./export_results.sh`, official-results and
  Kaggle-reference documents.
- Verified here (CPU): 156 tests; the real 5,010-video folder counted correctly; a 40-video chain
  (prepare, quick training, validation report, export, final test refused for a subset); the app in
  the browser. Nothing ran on the Lab PC. Nothing committed.
- NEXT: owner copies `lab_pc` and the videos and follows the manual guide (or `bash run_all.sh`).

## One-command Lab PC run and professional UI - 2026-12-15 (later)

- Owner answers recorded as ADR-0052. `lab_pc/run_all.sh` now does setup, finds the videos, checks
  the PC, then prepares, trains (both GPUs) and writes the validation report in the background;
  resumable; never freeze/final. App redesigned; lab_pc guide and notes talk only about the Lab PC.
- Verified here (CPU): 142 tests; new UI in the browser. Nothing ran on the Lab PC. Nothing committed.
- NEXT: owner copies the new `lab_pc` to `~/lab_pc` and runs `bash run_all.sh`, then `./run_ui.sh`.

## Lab PC folder adapted to the real Lab PC - 2026-12-15

- Owner reported the Lab PC: Ubuntu 24.04.5, two RTX 3090, driver 580.196.07 (CUDA 13.0), i9-14900K,
  62 GiB RAM, `/` 115 GB free, 2.7 TB drive at `/media/dhrubo/df`, no `uv`, no `nvcc` (not needed).
- Owner authorised safe code/config fixes (ADR-0051). Changed `lab_pc/` only: one GPU per process
  (`hardware.gpu`, `--gpu`), optional two training jobs on different models, storage and GPU checks,
  PortAudio library, no text browser over SSH, new `lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md`.
  Research method, split, models and training-code identity unchanged.
- Verified on the Windows desktop (CPU): 132 tests passed; 40-video subset PASS; app checked in the
  browser. Nothing ran on the Lab PC or a GPU yet. Nothing committed.
- NEXT: owner copies the NEW `lab_pc/` (132 files) to USB, then COPY OK and Phase 2 at the Lab PC.

## Lab PC track started - 2026-12-14

- Built `lab_pc/` (129 files) for the owner's Ubuntu RTX 3090 Lab PC and verified it on the Windows
  desktop, CPU only: 112 tests pass, 30-video subset end to end PASS, app 17/17 PASS (ADR-0049).
- Guided execution started: Phase 0 (USB copy) in progress; tracker `lab_pc/agent/LAB_PC_EXECUTION.md`.
- Nothing ran on Ubuntu or a GPU. Kaggle repair/V2 paused, NOT_RUN. Nothing committed.
- NEXT: owner copies `lab_pc/` to USB, then runs the Phase 1 copy check at the Lab PC.

## All visible pending files committed and pushed - 2026-11-30

- Committed 169 remaining non-ignored files as `9918b78ff2cbf03a6b1fa271c236655cfa3fdc6f` and
  verified `origin/main` points to the same SHA. This includes the report bundle/archive, font
  files, workspace AGENTS.md, transport-recovery kit and report captures after owner confirmation.
- Ignored dataset/work/model artifacts remain local and uncommitted under repository protections.
  CSE499 project directory was not present in the workspace.
- Credential checks passed; no runtime tests were run. Kaggle repair/V2 remain **NOT_RUN**.
- NEXT: follow the owner's next direction.

## Scoped project changes committed and pushed - 2026-11-30

- Committed 139 project files as `fcd649f46f45d27652228634f35aae1c3aa854e3` and pushed `main`
  to `origin/main`; remote ref verified equal to local HEAD.
- Excluded the CSE498R report bundle by owner choice, the unrelated CSE499 report, private Kaggle
  recovery input, workspace AGENTS.md and generated report captures. These local files remain
  untracked and unchanged.
- Staged-path/credential checks and `git diff --cached --check` passed. No runtime tests were run.
- Kaggle transport-repair/V2 actual execution remains **NOT_RUN**. Next: follow owner direction.

## Session closed; Kaggle repair and V2 unrun - 2026-11-30

- Owner requested a memory update and stop here. `KAGGLE_TRANSPORT_REPAIR_20261129` and
  `KAGGLE_READY_V2_20261129` remain **NOT_RUN on Kaggle**, confirmed by owner.
- V2's saved local verification reports 17 regressions PASS and ten compiled notebooks with zero
  cells executed. These were read from prior records, not rerun today; cloud/GPU/training acceptance
  remains pending. Original 3,456-feature preparation/package PASS stays unchanged as prior evidence.
- Updated agent_docs current handoff, history, status, paths, open items and check ledger. No source,
  dataset or package edits, runtime execution, final attempt, installation, upload, commit or push.
- NEXT SESSION: read `agent_docs/current_task.md` and follow the owner's new direction. If Kaggle
  is chosen, inspect V2 README and actual input/output state before preflight. Another task can be
  selected while this work remains pending. No further work runs automatically at session close.

## Kaggle source archive transport recovery ready - 2026-11-29

- Owner notebook bootstrap failed before training: Transport hash mismatch source_snapshot.zip.
  Local original source archive is intact: 409,093 bytes, SHA-256 9aead4fea7ae1e1c4281f38ac22d00333447fc6534ace9cee23767788a7ef2aa.
  Original full upload ZIP still has its recorded hash. Exact mounted Kaggle failure type UNKNOWN.
- Built code-only recovery kit with encoded original source and ten patched wrappers under
  versions/full_v1/notebooks_transport_recovery. Original package/notebooks/data/model code retained.
  Recovery copies only declared payloads into writable storage and retains all original hash checks.
- Fourteen stdlib transport regressions PASS; all ten notebook JSON structures/Python cells compile.
  Full nbformat-library validation unavailable in bundled runtime; no installation performed.
- Kit download saved; work/export/full_v1/KAGGLE_TRANSPORT_REPAIR_20261129.zip, 449,726 bytes.
  NEXT owner: create private code-recovery dataset with SOURCE_SNAPSHOT_BASE64.txt, attach it beside
  original features, import repaired notebook 00. Kaggle re-execution/actual preflight remain pending.

## Reversible work cleanup complete - 2026-11-29 21:09 Asia Dhaka

- Owner requested unused work files moved to junk for later deletion. MEASURED 1,554 files,
  237 move groups, 90,207,488 bytes quarantined in work/junk/20261129T210831882. Zero deletions.
- Every moved file hash PASS; verified Kaggle package still has all 3,491 matching payloads and
  eight protected-file checks passed. Current data, upload ZIP, latest code ZIP, registry, logs,
  paired sources/reviews and report builders/templates kept at their original paths.
- Five permission-denied pytest_tmp directories left unchanged; paths recorded in SKIPPED.csv.
  Move maps/results/restore helper: work/cleanup_records/20261129T210831882. Folder map: work/README.md.
- Suggested private Kaggle title: BdSL Full V1 Derived Features. Title is a suggestion, not a new
  research decision. Next: user private dataset upload and notebook 00; cloud execution NOT_RUN.

## Local preparation and Kaggle package complete - 2026-11-29 13:24 Asia Dhaka

- Actual owner ResumeAndPackage operator/20261129T083704617 finished PASS at 13:24:50.
  Extraction 3,456/3,456 PASS with no failed_this_call, QC PASS, data freeze READY,
  train-only preprocessing PASS, package and independent verify_package exit 0.
- Source/paired workbooks and old k400 locks unchanged in final report. Test not evaluated.
- Package: work/export/full_v1/kaggle_package_20261129T083704617, 3,491 payload files,
  MEASURED 230,060,873 bytes. Privacy/schema/hash checks PASS; Kaggle execution unverified.
- Created local upload ZIP BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip:
  MEASURED 231,451,368 bytes; every payload and manifest SHA-256 verified inside the archive.
- NEXT user action: private Kaggle dataset upload of that ZIP, import notebook 00, attach the dataset,
  select GPU and run preflight. Training/validation/final evaluation/new avatar outputs NOT_RUN.

## Live checkpoint - 2026-11-29 12:55 Asia Dhaka

- MEASURED saved-file count 3,110/3,456; 346 remain. One validated active operator, PID 11216,
  operator/20261129T083704617, extract_full. No final operator report or data freeze yet.
- This is extraction progress only, not complete QC or model training. Existing ResumeAndPackage
  continues with QC/freeze/preprocessing/package if each preceding step succeeds. Next owner action
  after final PASS is private Kaggle upload and notebook 00, then training notebooks 01-04.

## Monitor correction and concurrent operator recovery - 2026-11-29 Session 38

- A newer 08:41 operator (PID 5072) failed at 09:10 with WinError 32 on a shared generated
  extraction intermediate. An older 08:37 operator (PID 11216) is still running extract_full.
  The old monitor/launcher only checked the latest receipt, hiding the older active process.
- Fixed discovery to select validated live operators across all log folders and then the latest
  completion time. Added operator-level duplicate checks and an exclusive OS-owned execution lock.
  Seven focused PowerShell regressions PASS; actual duplicate launch guard rejects the live job.
- MEASURED independent integrity audit: 1,326 files / 162,463 frames PASS at 09:19. Feature version
  and all four extraction source identities unchanged. File count continues to rise under PID 11216.
- No active process stopped/restarted; no saved feature deleted. NEXT: run watch_full_v1.ps1 again,
  let PID 11216 finish extraction/QC/preprocessing/package. Full model training/results still pending.

## Owner resume and independent operating guide - 2026-11-29 Session 37

- Owner launched background ResumeAndPackage at 08:41 local, PID 5072. Confirmed live extract_full
  and increasing feature count: 1,181 at 08:51, 1,197 at 08:54, 1,231 at 09:01. These are counts,
  not full semantic QC. New owner suite: 310 tests PASS in 53.55 seconds.
- Added read-only watch_full_v1.ps1: optional foreground count/phase monitor, completion/failure/
  interruption message and best-effort beep. Parse and actual -Once checks PASS; no auto-restart.
- Delivered independent English owner guide covering monitoring, failure recovery, package checks,
  Kaggle upload/notebook order/resume, results/verification, final-once and local avatar demonstration.
  Word created; native Word rendering unavailable (COM 80070520; bundled LibreOffice missing).
  Separate PDF: MEASURED 11 pages, all visually inspected, zero out-of-bounds characters.
- Downloadable guide DOCX/PDF and updated 147-payload code ZIP saved successfully; identities and
  exact links retained in work/full_v1/handoff_build_20261129/saved_identities.json.
- Extraction/QC/freeze/package still running or pending; full-study Kaggle training/results remain
  NOT_RUN. Next owner action: watch_full_v1.ps1, then follow the guide after actual operator PASS.

## Current morning recovery - 2026-11-29

- Owner run 20261129T004353020: MEASURED 310 tests PASS in 49.60s, P02/manifest/draft split PASS.
  Full manifest: 5,010 rows, 3,456 unique recordings, no conflicting normalized labels per hash.
- Extraction interrupted: Windows unclean reboot event at 02:59 local after last save 02:58:35.
  Underlying cause UNKNOWN; no final operator report and no extraction process currently running.
- MEASURED 1,103 saved features / 128,528 frames independently audited PASS; 2,353 remain.
  Extraction source identities unchanged; saved features reusable. Data freeze/package still absent.
- Added read-only audit, fault-injection audit tests, ResumeAndPackage, live status, background
  launcher and status command. Audit fixture tests PASS (5); PS parsing PASS; launcher DryRun PASS.
  Actual new background/resume run NOT_STARTED. Python still denied on agent connection.
- Timing: mean MEASURED 7.00353 s across 1,101 rows; remaining extraction ESTIMATE 4.58h at same
  speed (roughly 4-6h), plus UNKNOWN QC/preprocessing/package time. No training time included.
- Next owner-terminal command: tools/start_full_v1_background.ps1. Monitor tools/status_full_v1.ps1.
  Recovery guide/evidence: agent_docs/OVERNIGHT_RECOVERY_2026-11-29.md and saved recovery_assessment.json.
- Final handoff: 144 code/notebook/guide payload hashes PASS; registry now 12 rows, with two new
  engineering-only records. Background launch still NOT_STARTED; no new model result is claimed.

## Latest - 2026-11-29: complete P00-P16 scope; repair actual Prepare failure

- Owner clarified the request is all remaining P00-P16 work, not only the P16 guide. Existing
  bulk authorisation applies; no new per-part go. Full part map: agent_docs/P00_P16_REMAINING_WORK_STATUS.md.
- Newly inspected owner Prepare 20261129T001658703: 304 tests PASS in 47.35s, P02 actual pairing
  PASS; manifest FAIL on WinError 5 replacing manifest_cache.json. Four protected hashes unchanged.
- Actual P02: 5,010 rows, 1,548 expanded / 3,462 same_as_gloss; 3,378 normalized unique glosses.
  Manifest cache contains 1,342 readable, resumable video records. Full features/freeze not created.
- Wrote bounded Windows replacement retries and batched manifest cache checkpoints; added six
  regressions (NOT_RUN). Old 304-test success predates these source edits; actual fix not yet verified.
- Added one local operator action: PrepareAndPackage. It verifies current code, resumes preparation,
  then packages if successful. Agent Python still denied; owner normal terminal is required.
- P16 full guide and ten-notebook handoff ZIP delivered; its files/hashes PASS, cloud execution NOT_RUN.
- Next: tools/run_full_v1.ps1 -Action PrepareAndPackage, inspect actual report, then Kaggle workflow.
  No actual feature package/trained models/metrics/new final attempt/cloud upload yet.

## Current - 2026-11-29: owner-PC engineering verification PASS

- MEASURED saved owner run 20261129T000908685: Python launch, CLI help, pytest and notebook
  schema/Python cell compilation PASS. Pytest: 304 passed in 51.35s. Notebook cells executed: zero.
- Compared 130 source/config/helper/viewer/notebook files with the handoff ZIP: zero differences.
  Original/paired workbook and old k400 split/final-lock hashes unchanged. Acceptance evidence:
  work/full_v1/operator/20261129T000908685/acceptance.json. Registry now eight rows; no new ML run.
- Agent-side Python still fails uv child spawning (permission denied); owner terminal works.
- Next: owner runs tools/run_full_v1.ps1 -Action Prepare. Full-corpus features/QC/freeze/preprocessing
  remain NOT_RUN; feature-upload package NOT_CREATED. Training/final evaluation/upload NOT_RUN.
- Do not ask for another go. After real Prepare PASS, inspect its artifacts and proceed to Package.

## Active handoff - 2026-11-28, P02-P16 implementation batch

- Authorised: all remaining implementation (ADR-0047); no repeated per-part go needed.
- Done as source: full CLI/data/features/three motion families/Model A/resume/evaluation/final
  protocol/reference/common VRM recorder/optional local UI/packager/return verifier and regression tests.
- Delivered files: ten operational notebooks in versions/full_v1/notebooks/ and the English
  versions/full_v1/README_KAGGLE.md. JSON checks PASS; Python/Kaggle execution NOT_RUN.
- Measured checks: both viewer JS syntax checks PASS, five native-process checks PASS, Git
  whitespace check exit zero, four protected workbook/legacy-lock hashes unchanged.
- Actual operator Verify: FAIL at Python launch (permission denied); current pytest and all
  full-data extraction/training/evaluation/browser recording NOT_RUN. Historical P01 suite is not
  acceptance evidence for this new batch.
- Next: owner-PC tools/run_full_v1.ps1 -Action Verify; repair real failures, then Prepare, then
  Package. Full feature-upload package NOT_CREATED; new model results/human reviews do not exist.
- No install/download/upload/commit/push/video copying/final-test attempt performed.
- Detailed part status: agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md.
- Delivery: work/export/full_v1/BDSL_FULL_V1_CODE_NOTEBOOKS_20261128T235759596.zip;
  MEASURED 137 payload files, 399,244 bytes, archive payload hashes PASS. This is source/notebooks,
  not the full feature dataset. Global work/registry.csv now has seven records, zero new ML runs.

Updated: 2026-11-28.
Latest authorisation: P02-P13 as one implementation batch (ADR-0046). In progress; no additional
go prompt between these parts. Notebook/package delivery P15, operation guide P16. Current code
generation is not a trained result; agent Python still cannot launch (permission denied).
Current: proposal 06 approved (ADR-0045); P01 cumulative technical checks PASS, waiting for P02 go.
Latest owner-PC run: MEASURED 266 passed in 44.72s; Python/environment/source snapshot PASS.
Fixed PowerShell treating Git stderr warning as terminating failure; five native regressions PASS,
actual Git exit 0. Original owner FAIL report preserved; completion_20261128/completion.json records
cumulative acceptance and explicitly says the whole wrapper was not rerun after this PS-only fix.
Delivery: work/export/BDSL_P01_DELIVERY_2026-11-28_v2.zip; corrected report hash text. The first
review bundle is superseded; actual source/paired/lock bytes were always unchanged.
See agent_docs/P01_IMPLEMENTATION_REPORT.md and tools/verify_p01.ps1. The older agent launch
failure below is historical; owner-PC tests have now run. No active research model training job.
Current source snapshot: work/full_v1/foundation/completion_20261128/P01_SOURCE_2026-11-28.zip,
MEASURED 100 source files with payload hashes verified; all four protected workbook/lock hashes
unchanged. Full-dataset training notebooks/features package remain later implementation.

Historical report-production entry: CSE498R report created on the owner's explicit request. The local folder
CSE498R_LaTeX_project contains five chapters, three appendices, nine figures, ten tables,
17 references and a 46-page PDF. The PDF is independently typeset from the same manuscript;
local TeX compilation is unverified because the offline bundle is absent. The source is prepared
for XeLaTeX on Overleaf. No new model experiment or proposal 06 approval occurred.
Research roadmap: Phase 4, first kaggle400 experiment completed.
Current owner workflow: approved proposal 06, P01 only; no further serial planning questions.
Latest clarification: explain notebook delivery, Kaggle operation, output transfer/resume and local
demo before asking for plan/P01 approval. See agent_docs/KAGGLE_OWNER_WALKTHROUGH.md.
The walkthrough preceded ADR-0045; the owner has now supplied plan/P01 go.
Authority: ADR-0032 to ADR-0045 and agent_docs/full_dataset_workflow_requirements.md.

## Done

| Item | Status and evidence |
|---|---|
| Literature/design | Historical completed literature review; initial pipeline accepted in principle. Read ADRs through ADR-0031, proposals 03/04/05 and the pilot report for this inspection. |
| Pilot | Historical end-to-end engineering pipeline. MEASURED today: 50 selected VIDEO feature files and seven pilot notebook files exist. Pilot results remain pipeline tests. |
| kaggle400 | Historical completed Kaggle run. MEASURED from saved artifacts: 400 feature files in train/val/test folders; ten notebooks parse as notebook JSON; three main training runs have seeds 42/43/44, device cuda:0 and dirty=false. |
| Dataset mapping | MEASURED today: workbook has 5,010 data rows, 5,010 unique Index values and no empty Names values; 5,010 raw-video filenames match, with zero missing/extra IDs. No video payloads were decoded or rehashed. |
| Manifest | MEASURED from unchanged saved manifest: 3,456 distinct stored SHA-256 values, 3,378 normalized sentences. Manifest and S1_v0 CSV SHA-256 match their recorded metadata. |
| Dataset label policy | OWNER-CONFIRMED: FinalSheet2.xlsx Names/Index is the real dataset gloss source for every subset of this corpus; recorded in ADR-0032. No expert-review event is inferred. |
| Working rules | Legacy blocking conditions removed as prerequisites by ADR-0033; explicit current phase/action approvals retained. Banglish chat and English files recorded in ADR-0034. |
| Tracking | Created this progress file, requirements record, exact inspection-command ledger and header-only ignored work/registry.csv. Existing k400 registry preserved (MEASURED: ten rows). |
| Phase 1 assessment | Owner authorised "Phase 1 go". Created agent_docs/PHASE1_FIX_FIRST_2026-11-28.md with thirteen proposed fixes, impact and ESTIMATE/UNKNOWN effort. No design/fix selected or implemented. |
| Synthetic paired workbook | Owner explicitly authorised this data step during Phase 2. MEASURED saved files: 5,010 rows, 1,548 expanded, 3,462 same_as_gloss, zero blanks. Original Index/gloss/order and source workbook hash preserved. ADR-0035 records the latest no-blank/near-copy exception. |
| Pair review and split artifacts | MEASURED: 100 random unique-gloss review samples, 50 per type; complete retained list has 2,117 unique glosses covering 3,462 rows. Draft split train/val/test 4,051/583/376; known duplicates/blocks and identical inputs are split-disjoint. Independent saved-XLSX/CSV checks PASS; review itself NOT_PERFORMED. |
| Phase 2 update | agent_docs/PHASE2_DISCUSSION_PLAN.md records confirmed data direction, draft split, synthetic/copy-sensitive reporting and remaining discussion. It is not proposal 06. |
| Model-count scope | OWNER-CONFIRMED ADR-0036: existing Model B counts within the learned total; ADR-0039 now selects three learned families. B0/B1 are additional baselines. |
| Available time | OWNER-CONFIRMED ADR-0037: one-week delivery window. ESTIMATE calendar endpoint around 2026-12-05; exact institutional cutoff UNKNOWN. No completion-time benchmark or guarantee. |
| Kaggle resources | MEASURED owner-reported current account UI: 30h available of 30h, ADR-0038. Exact GPU/VRAM/throughput UNKNOWN; no future reset or dual-GPU speedup assumed. |
| Motion-family selection | OWNER-CONFIRMED ADR-0039: Model B + attention BiGRU + compact Progressive Transformer adaptation; B0/B1 additional. Model A separate; frozen BanglaBERT-small not a required fourth model. Exact sizes/settings and implementation pending; three seeds retained. |
| Rendering choice | OWNER-CONFIRMED ADR-0040: 3D VRM avatar, same model-panel settings, real reference and skeleton debug. Multi-model/reference automation not implemented. No generated-human pipeline selected. |
| Sequence strategy | OWNER-CONFIRMED ADR-0041: complete sentence/gloss/video pairs, length-aware batching/masks and smaller batches for long clips. No arbitrary cuts or silent truncation; exact settings/GPU fit pending. |
| Reviewer availability | OWNER-REPORTED ADR-0042: BdSL-competent reviewer available during this window. Review NOT_PERFORMED; exact role/count/protocol/text-review capability pending. No reviewer contacted or qualification/result invented. |
| Package scope | OWNER-CONFIRMED ADR-0043: derived motion, Names/synthetic text/type/split metadata and pinned code/config/notebooks; private owner-only. No raw video/image/face mesh or personal reviewer details. Actual package audit/upload pending; no upload permission exercised. |

## In progress

Latest: owner requested all remaining planning together now (ADR-0044). Created
research/design_proposals/06_full_dataset_kaggle_execution_plan.md. MEASURED structure check:
18 parts, each with all 11 required fields; balanced code fences and no trailing whitespace.
Confirmed choices preserved; remaining defaults/settings are PROPOSED for one plan review.
This is a full plan, not completed model implementation or a tested Kaggle training package.
Local review bundle ready: work/export/BDSL_PLANNING_REVIEW_2026-11-28.zip. MEASURED 11 payload
files plus manifest, 577,496 bytes; every archive payload hash matches. Source/paired workbook
and historical test-lock hashes match their saved values. No training/extraction/upload ran.

No active runtime job. Phase 0/1 complete; core Phase 2 choices recorded; proposal 06 awaits approval.
G24 answered: no separate natural
Bangla exists; Model A's intended task is synthetic Bangla_Sentence -> original Names. Dataset
loader/trainer integration and all new model metrics remain pending. Inputs are synthetic, with
overall and per-type scores required; natural-human-input generalization cannot be claimed.

Historical pairing-step evidence (before proposal 06 was drafted):
Node/artifact-tool data generation and PowerShell saved-file checks ran. Managed runtime tools and
venv Python failed; the existing bundled Node runtime worked without installation. Independent
readback found CSV whitespace trimming; corrected CSV quoting, rebuilt and verified PASS.
No training, extraction, demo inference, dependency action, upload, commit or push ran. No proposal 06.
No model experiment has been added to the global registry; the later report-artifact row is
documentation-only. Original workbook and old test lock remain unchanged.
Final scope verification PASS: 14 artifact hashes match, derived files ignored, no proposal 06,
no tracked engine/config/test/viewer/version/shared/source-workbook edits; git diff --check exit 0
with existing line-ending warnings. These checks do not resolve the F03 line-ending portability issue.

## Existing problems and missing capabilities

These are findings, not a fix plan, and do not create an additional administrative gate.

| Finding | Evidence classification |
|---|---|
| Line-ending reproducibility | MEASURED today: core.autocrlf=true and .gitattributes absent. Raw manifest/split hashes currently match; cross-checkout stability still needs work. |
| Old claims are stale | MEASURED from current code and saved runs: CUDA/device support and clean k400 package provenance already exist. The pilot report's no-GPU/all-dirty statements describe the old pilot snapshot only. |
| Label ingestion differs from new owner policy | MEASURED code inspection: current trainers/demo still use G0 or historical reviewed/mock CSV paths. FinalSheet2 real-gloss designation is documented, not yet implemented in a new loader. |
| Separate Model A task | OWNER-CONFIRMED ADR-0035: no separate ordinary Bangla; synthetic pairs created. MEASURED: 3,462 near-copy rows require separate reporting; no human/video review or human-input generalization evidence. Trainer integration remains missing. |
| Full-corpus pipeline | MEASURED source inspection: shared extraction rejects non-pilot50; training CLI choices are pilot50/kaggle400. A full.yaml alone does not supply full-corpus training. |
| Model comparison | MEASURED model inventory: existing A-GRU and NAR Model B/B0/B1 exist. Requested new motion architectures and their full-data comparison are missing. |
| Motion quality | HISTORICAL MEASURED k400 test: Model B gloss velocity ratio 0.14, hand-energy ratio 0.03; lower coordinate error than B0/B1 but strongly damped motion. |
| Feature quality | HISTORICAL MEASURED k400 QC: mean per-clip left/right hand detection coverage 63.35%/25.27%. Hand-side/mirroring and full-corpus QC remain unresolved. |
| Long sequences | MEASURED from saved manifest: duration min 1.300 s, median 6.3515 s, max 47.731 s. The corpus is not uniformly 10-30 s. Full-data length handling is not validated. |
| Evaluation independence | Historical k400 final-test lock is consumed and unchanged. New paired-data draft excludes known prior exposure from test; unknown shared segments and final study freeze remain pending. No model test evaluation ran. |
| Retrieval/rendering | MEASURED source inspection: B1 is token-Jaccard retrieval, not semantic embeddings. Current demo uses G0 then Model B; Model A is not in its inference path. Skeleton exporter uses mp4v with recorded browser incompatibility; browser VRM records webm manually. Full automated real-video + multiple-model comparison is missing. |
| UI/package | Requested Gradio/Streamlit UI and full-corpus multi-model derived-features Kaggle package are missing. Existing Kaggle workflow targets k400 and included its older raw-video exception. |
| Runtime verification | Last recorded full pytest: owner-reported 238 passed before cleanup. Post-cleanup/full current suite UNKNOWN; not run today and not a prerequisite to Phase 1. |
| Documentation | Several old handoffs disagree and some stored text contains question-mark replacements. New authoritative instructions are in English; historical claims are not retroactively rewritten. |

## Next

Run tools/verify_p01.ps1 on the owner's existing normal-PC environment and inspect its actual
verification.json/logs. Plan/P01 already approved (ADR-0045); do not request plan approval again.
Resolve current runtime/test failures under the existing go. P01 acceptance remains incomplete.
P02 and later data/model/notebook/package steps retain their later go. No active ML runtime job.

Phase 1 source findings: inference length/token caps; unsafe B1 empty-safe-pool fallback with
historical impact UNKNOWN; existing velocity loss but position-only validation monitor; incompatible
global/version registry schemas; old raw-video packager forbids .npz; state hashed before final event.
Full evidence/impact/proposed corrections/effort: agent_docs/PHASE1_FIX_FIRST_2026-11-28.md.

## Blocked

No inherited project-policy blocker applies to this workflow.
Pending owner phase decisions are the explicit requested sequence, not reinstated old prerequisites.
Actual missing capabilities, accelerator throughput, exact deadline cutoff and independent linguistic validation
remain accurately recorded as missing/UNKNOWN until resolved.

## 2026-11-28 - Requested original-template report revision

Completed the report revision to 65 verified PDF pages, within the owner's 60-70 limit.
CSE498R_LaTeX_project/ contains the complete Overleaf source, PDF and editable DOCX: five chapters,
21 figures, 18 tables and 17 references. The DOCX retains all 53 original template style definitions,
defaults and Letter/one-inch geometry. Actual saved experiment plots and video frames have provenance.
No appendix/abbreviations pages added. Structural/PDF-margin/image-hash/ZIP checks PASS. Native
Word rendering and TeX compilation remain unverified; exact cross-renderer identity is not claimed.
This documentation task does not change any ML milestone, historical result or proposal 06 gate.

## 2026-11-28 - Original front structure and real VRM report outputs

Rebuilt the owner-requested report to 68 verified PDF pages (65-70 target). Restored original
front-matter blank lines, approval/declaration structure and aligned author-ID columns. Exact
latest uploaded template bytes match the retained original. Captured 15 actual VRM renders from
five saved test outputs into versions/report_captures/2026-11-28/. Report: 22 figures, 19 tables,
17 references. Saved model results remain unchanged; no training/new ML inference/final scoring.
PDF/image-provenance/source/archive checks PASS. TeX compilation and cross-renderer identity remain
unverified. No full-data model milestone or proposal 06 gate changed.
