# P00-P16: Complete implementation scope and remaining execution

LATEST 2026-11-30 (Asia/Dhaka): session closed after documentation update. Owner confirms
`KAGGLE_TRANSPORT_REPAIR_20261129` and `KAGGLE_READY_V2_20261129` have NOT_RUN on Kaggle.
No preparation, training, cloud acceptance or final evaluation was performed today. Prior local
preparation/package PASS is retained; completed preparation must not be restarted from old notes.
Next session may resume V2 preflight or follow a different owner-selected task. The authoritative
pause, exact kit locations and conditional restart are in current_task.md. Earlier dated directions
below are historical; prior implementation authority is preserved without an automatic run now.

LATEST 2026-11-29 13:24: actual ResumeAndPackage final PASS, all 3,456 features and QC/data freeze/
train-only preprocessing/verified feature package ready. Local upload ZIP is
work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip. Next: private Kaggle dataset
upload and 00 preflight, then actual training. Model metrics/final evaluation/rendering still pending.
Older pending-preparation paragraphs below are historical; do not restart completed preparation.

LATEST 2026-11-29 morning: owner run 20261129T004353020 passed 310 tests, completed P02/P03 and
saved 1,103 features before an unclean reboot near 02:59. Independent saved-feature audit PASS;
2,353 remain. Do not restart completed manifest/benchmark steps. Normal terminal command:
tools/start_full_v1_background.ps1; monitor tools/status_full_v1.ps1. No full data freeze/package,
trained models or final metrics yet. See OVERNIGHT_RECOVERY_2026-11-29.md for current evidence.

Updated: 2026-11-29, Asia/Dhaka. The owner clarified that the request covers all remaining work
from P00 through P16, not merely a P16 operating guide. Existing ADR-0047 already authorises
implementation across this range; no new design/ADR or per-part approval is required.

## Actual newest evidence

- Owner Verify `20261129T000908685`: MEASURED 304 tests PASS in 51.35s; notebook schema/code
  compilation PASS for ten files; no notebook cells executed.
- Newer owner Prepare `20261129T001658703`: MEASURED 304 tests PASS in 47.35s and P02 pairing
  PASS, then manifest cache replacement FAIL with WinError 5. This is the current operational
  failure; it is distinct from the earlier assistant-only Python launch failure.
- P02 measured coverage: 5,010 rows; 1,548 expanded, 3,462 same_as_gloss, zero reclassifications;
  3,378 normalized unique gloss representatives. Original/paired workbook hashes unchanged.
- MEASURED recoverable manifest cache: 1,342 records. It is readable and not marked read-only.
  No complete new manifest/data freeze or full feature inventory exists yet.
- The replacement denial's exact external cause is UNKNOWN. Do not claim antivirus, another
  process or ACLs were proved to be responsible from an error code alone.

## What changed after that failed Prepare

1. `src/bdsl/io.py`: retry only Win32 replacement errors 5/32/33 with bounded backoff. The existing
   destination stays intact until an atomic replacement succeeds. Persistent denial still raises;
   there is no delete-destination, direct-overwrite or permission-changing fallback.
2. `src/bdsl/full/data.py`: checkpoint manifest cache after a batch of 25 newly probed records
   and at normal completion/error boundaries instead of rewriting the growing JSON every video.
   Existing valid cached hashes/metadata are reused; an interruption can repeat recent unsaved probes.
3. `tests/test_io.py`, `tests/test_full_study.py`: six new regression cases cover transient Windows
   errors, persistent failure preserving old bytes, unrelated errors and batched-cache/resume behavior.
   These new cases are NOT_RUN on the assistant connection. Earlier 304 passes predate the patch.
4. `tools/run_full_v1.ps1`: new `PrepareAndPackage` action performs the common checks once, then
   prepares/finalizes/preprocesses the full corpus and builds/verifies the feature package if successful.
   It stops on a real failure. It does not install/download/upload/train or score a final test.

## Every part: existing output versus what remains

| Part | Existing work/evidence | Remaining actual execution |
|---|---|---|
| P00 | Project/document inspection and source-of-truth audit recorded | No new inspection phase approval needed |
| P01 | Reproducibility/hash/snapshot/registry foundations; prior engineering acceptance | Verify the new Windows writer patch in the owner runtime |
| P02 | Actual original-Names/synthetic paired-source adapter PASS on all original rows | Real human/video review is still NOT_PERFORMED |
| P03 | Connected split/aliases/exposure code; 1,342 manifest-cache records | Resume complete manifest and disjoint draft split |
| P04 | Full-sequence fresh-process extractor/QC/segment candidates/freeze implemented | Extract every eligible unique recording, inspect QC, freeze actual data |
| P05 | Train-only scaler/vocabularies/buckets/guards/benchmark implemented | Fit on frozen full train split; measure actual GPU fit/throughput |
| P06 | Model A and copy baseline implemented and prior synthetic engineering tests PASS | Train required seeds on full synthetic-input pairs |
| P07 | Existing NAR Model B, B0/B1 implemented and prior engineering tests PASS | Train full-data Model B seeds and evaluate baselines |
| P08 | Attention BiGRU continuous-motion model implemented; prior engineering tests PASS | Train full-data seeds |
| P09 | Compact causal/counter Transformer adaptation implemented; prior engineering tests PASS | Train full-data seeds; do not call this exact paper reproduction |
| P10 | Checkpoint/RNG/order resume, validation selection, registry and immutable freeze implemented | Complete actual experiment matrix and freeze selected runs |
| P11 | Metrics/blocks/CIs/subsets/plots/once-only ticket and blank human forms implemented | Actual frozen final attempt and actual human outcomes, if approved/performed |
| P12 | Exact lookup and pinned-local LaBSE cosine implementation | Actual semantic encoder/dependency availability/index not yet verified |
| P13 | Common VRM/reference panels and one-pass local WebM recorder; JS syntax PASS | Actual trained motions, browser playback/recording and comparison video |
| P14 | Optional localhost Gradio source implemented | Dependency/runtime/demo remains unverified; CLI/viewer is available path |
| P15 | Ten notebooks, strict packager/manifest/privacy/hash checks implemented | Build the actual full feature package after preparation; execute cloud preflight |
| P16 | Complete operating guide, restore/return/checksum workflow and notebook handoff delivered | Actual private upload, training/resume/return and model demonstration |

Full-corpus training/metrics/rendering are dependencies of real study completion. Written code or
a passing unit suite cannot replace those measured outputs. No phantom checkpoint/video/review
or result table is created to fill a missing row.

## One next command for all remaining local preparation and packaging

EXECUTABLE in the existing normal owner PowerShell terminal:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\run_full_v1.ps1 -Action PrepareAndPackage
```

This runs current engineering checks, resumes the audit, then performs extraction, QC, split freeze,
train-only preprocessing and verified package construction. Keep the terminal/PC running. Source
workbooks/videos and historical locks are protected. Total wall time is UNKNOWN until measured.
The existing 1,342 cached records are reused when byte-count/mtime identities match.

The printed dated `verification.json` must say action PrepareAndPackage / PASS, and the package
operation must print its real new folder, hash/coverage/privacy check status and byte/file counts.
Only that actual package is the feature upload payload. A code/notebook/guide ZIP is not equivalent.

The assistant cannot launch its uv Python child (actual permission-denied retry persisted), while
the owner terminal can. This is the necessary owner-runtime handoff, not another approval gate.
New tests and the actual manifest/extraction fix must be verified by that run before calling them PASS.

After the package is real, `versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md` contains the entire
private Kaggle notebook/attachment/GPU/resume/results-return/avatar workflow. Do not rerun old k400
test data or consume a new final attempt during debugging. External actions remain explicit;
this local operation does not silently install/upload/commit/push or copy source video.
