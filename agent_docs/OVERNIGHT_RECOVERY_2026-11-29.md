# Overnight extraction recovery: actual state and next action

Date: 2026-11-29, Asia/Dhaka. Root: D:/sign_avatar_cse498r.

## What happened

Owner run `work/full_v1/operator/20261129T004353020/` was interrupted during full extraction.
There is no final verification.json. Windows recorded an unclean reboot at 02:59:04 local,
immediately after the last feature save at 02:58:35; another unclean reboot occurred near 04:02.
The underlying power/hardware/OS cause is UNKNOWN. No Windows Update or power-cut diagnosis is
inferred. No extraction Python process was running during inspection.

## Measured state

| Item | Evidence |
|---|---|
| Owner engineering suite | MEASURED 310 passed in 49.60s, including Windows writer/cache fixes |
| P02 | PASS: all 5,010 original rows |
| Manifest | PASS: 5,010 rows, 3,456 unique video hashes, no conflicting normalized labels per identical recording |
| Draft split | PASS: train/val/test rows 4,051/583/376, 3,339 blocks; signer-disjointness UNKNOWN |
| Benchmark | PASS, feature version 896c20d2d99047056ab0c7c99395e7aad925ddedcc2290766ec8a4c8a360b563 |
| Saved complete features | MEASURED 1,103 files, independent integrity/provenance audit PASS |
| Saved frames | MEASURED 128,528; extraction coverage, not model accuracy |
| Remaining unique videos | MEASURED difference 2,353 |
| Previous timing | MEASURED 1,101 rows, mean 7.00353 seconds/row, zero saved extraction failure rows |
| Freeze/preprocessing/actual feature package | NOT_CREATED |
| Full-study training/final metrics | NOT_RUN; new final test NOT_ATTEMPTED |

The audit checks every NPZ/NPY shape, finite values, flags, timestamps, source SHA and four
extraction-code hashes. It is not semantic/full QC. The extractor implementation was preserved;
saved features are reusable. Report: `work/full_v1/recovery/audit_20261129T082246702/feature_audit.json`.
The final audit includes each ZIP member's CRC32, not just array shapes and numeric values.
One generated request JSON remains from the reboot; it is not counted as a feature. The resume
extractor handles its own intermediate normally. No source recording or saved feature was deleted.
The features.csv inventory still reflects the benchmark because the full call had not reached its
final inventory rebuild. The audited files on disk are the actual progress evidence.

108 Python/config files match the delivered snapshot. Original/paired workbook and old k400 locks
retain their hashes. Required package distribution metadata was found, including matplotlib; this
is metadata evidence, not a new import test. Assistant Python still cannot spawn its uv child.

## Recovery changes and tests

- Independent audit: `tools/audit_full_v1_features.ps1`, using installed Node without downloads.
- Five copied-derived-fixture checks PASS: valid input, truncated ZIP rejection, NaN rejection,
  wrong CRC rejection and original feature unchanged. Six PowerShell parser checks PASS.
  Launcher DryRun PASS; temporary native idle-sleep request and release both tested PASS.
- `ResumeAndPackage` skips completed pairing/manifest/split/benchmark, saves old timing/failure CSVs
  under its new log folder, audits/resumes features, then QC/freezes/preprocesses/packages.
- `live_status.json` records each active phase before its native command, even if final report is
  prevented by a reboot. `tools/status_full_v1.ps1` displays phase, file count and report path.
- A separate hidden owner PowerShell launcher logs stdout/stderr and guards against duplicate
  recorded jobs. Actual background/resume execution is PENDING, not implied by a dry run.
- Optional KeepAwake prevents idle sleep during the operator and releases its request afterwards.
  It changes no permanent power plan and cannot prevent shutdown/reboots or power failure.

## One next command

Run in the normal existing owner PowerShell terminal:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\start_full_v1_background.ps1
```

It launches ResumeAndPackage with the working project Python and KeepAwake. The separate window is
intentionally hidden. Keep the PC powered on. Closing the launching terminal is not used to stop
the separate job. After another reboot, run the same launcher to resume again; it is not an automatic
startup service and no scheduled task is created.

Check progress in another normal PowerShell window:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\status_full_v1.ps1
```

Counts should rise from 1,103 toward 3,456. During later QC/preprocessing/package phases the feature
count stays constant. Completion requires final_operator_report_exists true and verification.status
PASS, not just a full file count. Failure details are in that report and its numbered logs.

Visible foreground alternative (do not run both methods):

```powershell
& .\tools\run_full_v1.ps1 -Action ResumeAndPackage -KeepAwake
```

## Remaining time and outputs

At the measured previous mean, missing extraction extrapolates to ESTIMATE 4.58 hours. Practical
estimate is roughly 4-6 hours of extraction plus UNKNOWN QC/preprocessing/package time. Throughput
may change with clip length, CPU and storage. No model-training time is included or guaranteed.

After actual PASS, a new `work/export/full_v1/kaggle_package_<timestamp>/` contains the verified
allowed derived features/text/splits/preprocessing, pinned source/configs/requirements, ten notebooks,
README and UPLOAD_MANIFEST.csv. That actual package is the private Kaggle upload payload.
Then follow `versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md`: private upload, 00 preflight, 01-04
training, 05 validation, 06 freeze, deliberate single final attempt, verified return and local VRM.
No full-study checkpoints/results/rendered comparison or human review is invented as completed.

No install/download/upload, source-video copying, commit/push or final scoring occurred.

Native power API reference: https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-setthreadexecutionstate.
