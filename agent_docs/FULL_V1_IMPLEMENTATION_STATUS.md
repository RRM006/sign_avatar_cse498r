# Full_v1 implementation and handoff status

## Authoritative session close - 2026-11-30

Session paused at the owner's request. `KAGGLE_TRANSPORT_REPAIR_20261129` and
`KAGGLE_READY_V2_20261129` are both prepared but **NOT_RUN on Kaggle**, confirmed by owner.
V2 adds runtime dependency setup while retaining exact-byte transport recovery. Its saved local
verification is not cloud acceptance. Local feature preparation/package PASS below remains prior
evidence; no preparation restart is needed. Training, full-study model metrics and final evaluation
remain pending. Next session may resume with V2 notebook 00 or follow another owner-selected task;
read current_task.md first. No runtime, source, package or data change in this session.

## Actual completed preparation - 2026-11-29 13:24

Owner operator/20261129T083704617 finished ResumeAndPackage PASS. All 3,456 features, QC, data
freeze, train-only preprocessing and verified feature package complete. Local ready-to-upload ZIP:
work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip. Manifest payload hashes
verified inside ZIP. Kaggle execution, training/metrics and full-study rendered comparisons NOT_RUN.
Current next step is private upload and notebook 00, not another Prepare/Package. Older status below
is historical. Source is pinned as a snapshot with dirty=True recorded, not falsely called committed.

## Current overnight recovery - 2026-11-29 morning

310 owner tests PASS; full manifest/draft split complete. Unclean reboot interrupted extraction
near 02:59 local. 1,103/3,456 saved features independently audit PASS; extraction source unchanged.
2,353 remain; no full freeze/preprocess/package or trained full-study results. Actual resume pending
normal owner terminal: tools/start_full_v1_background.ps1; monitor tools/status_full_v1.ps1.
See OVERNIGHT_RECOVERY_2026-11-29.md. Old NOT_RUN/manifest-failure statements below are historical.

## Newest execution/repair update - 2026-11-29

Owner Prepare 20261129T001658703: MEASURED 304 tests PASS in 47.35s and actual P02 pairing PASS
for all 5,010 rows, then manifest cache atomic replacement failed with WinError 5. Cache has 1,342
records; raw/paired/old-lock hashes remain unchanged. The exact external denial cause is UNKNOWN.
Windows replacement retry and batched manifest-checkpoint patches plus six regressions are now
written, NOT_RUN on the agent. Earlier 304-pass evidence predates these edits.
Current next action is owner-PC tools/run_full_v1.ps1 -Action PrepareAndPackage. Agent Python launch
remains denied. All local preparation/package steps are chained; real feature/training/cloud/render
acceptance remains pending. See P00_P16_REMAINING_WORK_STATUS.md for the complete requested scope.

## Acceptance update - 2026-11-29

MEASURED owner-PC Verify PASS: 304 tests passed in 51.35s; Python launch, CLI, and ten notebooks'
schema/ordinary Python cell compilation PASS, with zero notebook cells executed. Saved evidence:
work/full_v1/operator/20261129T000908685/verification.json and acceptance.json. Four protected hashes
unchanged; 130 source/config/helper/viewer/notebook payloads match the handoff ZIP exactly.
The current Python engineering suite, including synthetic checkpoint-resume regression, has now
run successfully on the owner PC. The dated NOT_RUN test statements below describe the earlier
assistant handoff; they are superseded only for those measured engineering checks. Full-corpus
preparation/features/training, Kaggle cell execution, semantic assets, actual VRM playback and
human reviews remain unmeasured. Agent Python still fails; owner terminal works.
Next executable owner-PC action: tools/run_full_v1.ps1 -Action Prepare, followed by Package only
after the real preparation report/artifacts pass. No additional go or new ADR is required.

Date: 2026-11-28 (Asia/Dhaka). Authority: approved proposal 06, ADR-0046, and the owner's later
instruction to finish all remaining parts (ADR-0047). No additional per-part go is required for
implementation. This report separates written code from executed engineering checks and research.

## Actual outcome

The new full-study source/CLI, config, tests, common VRM comparison viewer, optional local UI,
feature-only packager, result verifier, ten operational notebook files, operator scripts and Kaggle
guide have been written. They are a source/notebook handoff. The actual full-corpus feature package,
trained checkpoints, comparison metrics, rendered model videos and real human reviews do not yet
exist for this new study. Python launch from the assistant connection fails with access denied;
therefore current Python tests and notebook cell execution are NOT_RUN. Historical P01 owner tests
(266 passed) predate this batch and do not verify the new code.

## Part contracts and evidence

| Part | Written implementation / outputs | Actual acceptance status |
|---|---|---|
| P02 | Original workbook adapter, exact labels, synthetic/types, complete alias/sample review forms | Code written; Python adapter NOT_RUN; existing paired workbook independently verified previously |
| P03 | Read-only video hash/probe cache, aliases, label-conflict flags, connected groups, exposure-aware splits | Code written; fresh full manifest NOT_RUN |
| P04 | One fresh extraction subprocess per video SHA, full sequences, strict derived schema, QC/segment candidates, data freeze | Code written; new full extraction/QC NOT_RUN |
| P05 | Train-only streaming scaler/vocabularies, guards, full-clip buckets, GPU benchmark | Code written; full preprocessing/benchmark NOT_RUN |
| P06 | Synthetic text -> original Names, beam inference, copy baseline, type/row-weighted scores | Code written; new Model A training NOT_RUN |
| P07 | Existing NAR Transformer wrapper, full-duration inference, B0/B1 | Code written; full-data retraining NOT_RUN |
| P08 | Attention BiGRU continuous-motion family | Code written; training NOT_RUN |
| P09 | Causal continuous-pose/counter Transformer adaptation | Code written; training NOT_RUN; not an exact Saunders reproduction claim |
| P10 | Three-seed scheduling, exact checkpoint/RNG/order resume, validation selection, immutable freeze | Code/tests written; runtime/resume test NOT_RUN |
| P11 | Mask-aware units/DTW/native derivatives, block intervals, subsets, plots, final PC ticket/ledger, blank human forms | Code written; final evaluation NOT_ATTEMPTED; review NOT_PERFORMED |
| P12 | Exact paired-sentence lookup; local pinned LaBSE cosine index/query | Code written; semantic model/dependency availability UNKNOWN; no download |
| P13 | Common VRM/camera/light/smoothing, native durations, labelled real reference, local one-pass WebM recorder | Source written; both JS syntax checks PASS; browser playback/recording NOT_RUN |
| P14 | Optional localhost-only Gradio form, reusing the same inference/viewer workflow | Code written; dependency availability/runtime UNKNOWN |
| P15 | Allowlisted package/manifest/privacy/hash validation; ten real notebook JSON files | MEASURED ten notebooks parse as JSON; Python/Kaggle cells NOT_RUN; feature package NOT_CREATED |
| P16 | PC prepare/package, Kaggle clicks, bounded sessions/resume, outputs/return hashes, local demo guide | Guide written; actual Kaggle walkthrough execution NOT_RUN |

No part requiring runtime evidence is marked complete from source creation alone.

## Measured engineering checks this session

- Project connection recovered; existing partial full-study sources inspected and continued.
- MEASURED `node --check` exits zero for viewer.js and comparison_viewer.js. This is syntax only.
- MEASURED ten notebook files generated and parsed with PowerShell JSON; initial hashes recorded in
  `work/full_v1/notebook_json_checks_20261128.json`. IDs were added before that recorded generation.
- MEASURED five native-process regressions PASS in
  `work/full_v1/foundation/native_checks_20261128T234944904/native_checks.json`.
- MEASURED Git diff whitespace check exit zero, with CRLF warnings preserved as warnings.
- MEASURED `tools/run_full_v1.ps1 -Action Verify` FAIL at Python launch only. Report:
  `work/full_v1/operator/20261128T235015989/verification.json`; uv trampoline failed to spawn its
  Python child, permission denied (os error 5). Pytest and later operator actions did not execute.
- MEASURED source/paired workbook and legacy k400 split/final-lock hashes unchanged in that report.
- MEASURED fresh saved-pair verifier PASS: 5,010 rows, zero blanks, 1,548 expanded / 3,462
  same_as_gloss, 100 random review forms, 3,456 video hashes; duplicate/block/input/gloss checks
  remain split-disjoint. This reads saved artifacts, not a new Python adapter/training run.
- New Python regressions cover pairs, blocks/exposure, test access, feature byte identity/privacy,
  scaler masks/train-only fit, long-clip buckets, all model families/backward/native inference,
  causal decoding, duration guards, actual metrics, once-only markers, transport tampering,
  exact/unavailable references and interrupted-vs-continuous checkpoint equivalence. NOT_RUN.

## Begin here on the owner PC

EXECUTABLE NOW in the existing owner PowerShell environment; nothing installs/downloads:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\run_full_v1.ps1 -Action Verify
```

The script reports an exact dated log path. If Verify fails, repair the reported implementation or
runtime issue before treating the source as accepted. If Verify passes, run `-Action Prepare`, inspect
QC/split/feature provenance, then `-Action Package`. Full extraction wall time, package size, GPU
throughput and model quality are UNKNOWN until measured. Details: `versions/full_v1/README_KAGGLE.md`.

## Important practical limits

- The download ZIP is labelled CODE_NOTEBOOKS, not a ready feature dataset. Do not upload it and
  expect training to find a feature package. Prepare and Package produce the actual dataset.
- Never install desktop CPU torch over Kaggle CUDA torch. Actual package requirements are read
  from the installed environment; missing dependencies fail explicitly, no invented pins.
- The Progressive model is this project's compact causal/counter adaptation. Its source timing and
  learned quality must be measured; random-initialization benchmark is not a trained inference forecast.
- Source-preserving short phrases can be near-copies. All Model A claims are on synthetic input,
  with both types/copy baseline and unique-label/row-weighted estimates separated.
- Conservative shared-target fingerprints do not prove exhaustive shared-footage detection,
  signer-independent splitting, hand-side/mirroring correctness or linguistic validity.
- Nearest video is an illustrative reference, not ground truth. Semantic fallback stays explicitly
  unavailable without the actual pinned local encoder; no token-overlap fallback is called semantic.
- WebM container creation is distinct from visual playback review. The common renderer does not
  certify BdSL. Real-reference footage remains local and is never exported to the Kaggle package.
- Final notebook is disabled by default. A deliberate PC ticket consumes the persistent attempt;
  a crash is not automatically retried. There are no new test scores or fabricated reviewer outcomes.

No install/download/upload/video copying/commit/push/final-test scoring was performed.
