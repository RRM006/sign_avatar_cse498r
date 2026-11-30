# Full local preparation acceptance and upload ZIP verification

Date 29 November 2026 Asia Dhaka. User requested actual finish check and next action.

Ran status_full_v1.ps1 and read P04_extract/QC/freeze, P05 and P15 state. First read at 13:24:45
showed full 3,456 saved features, freeze present, final verify_package in progress. Immediate next
read showed COMPLETE and final verification.json PASS, created 13:24:50.9319 local.

Actual operator checks: Python/310 pytest tests/CLI/ten notebook compilations passed, extraction
exit 0 with no failed_this_call, QC exit 0, finalized frozen split exit 0, preprocessing exit 0,
package and independent verify-package exit 0. All four protected workbook/old-lock hashes unchanged.
No new final test, training or upload requested by this operator. Earlier failed concurrent run
and all its evidence retained, not relabelled.

Measured package: 3,491 manifest payloads, 3,456 features, 230,060,873 payload bytes. Exact root:
work/export/full_v1/kaggle_package_20261129T083704617. Finalized data hash
eb3f87b7cfb8f4839a7b5121e1863d62221d42dc2585d9f9f288ced5789aeef8. Split hash
156393107f02585538ba70d730232b0e63f901ce76d4cc67b52c8b4bf5ceed3b. Feature inventory hash
9ca5045a276f784dd00eb06ff0f378df67cc76f30ce476376961ccaea577c597.
Rows 4,051/583/376, known split checks PASS; signer-disjointness UNKNOWN and segment recall not
exhaustive. Five conservative segment candidates incorporated before freeze. No linguistic QC claim.

Read package directory/notebook names, CODE_SNAPSHOT.json and final package log. Executed source
is pinned in code/source_snapshot.zip; Git commit 2c20c428129d7c59f673074466242eaf5377143e,
dirty=True honestly recorded. No commit/push performed.

Created local ZIP with .NET ZipFile.CreateFromDirectory and NoCompression, without modifying any
verified package file. Exactly every manifest payload path/byte size/SHA-256 verified inside ZIP;
UPLOAD_MANIFEST.csv separately hash-matched and no extra file entries accepted.
ZIP: work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip.
MEASURED 231,451,368 bytes, SHA-256 c993203f95509a1a530c7e83cb208906b8c6b9253c5b6513ac9de075a2ffcf34.
Receipt: operator/20261129T083704617/upload_zip_verification.json, status PASS.
This ZIP stays on the PC; no derived features were uploaded to another service during delivery.

Updated progress/current task/requirements handoffs and engineering registry. No new ADR/design
decision. Next user action is private Kaggle upload and actual notebook 00 environment/CUDA
preflight, followed by training/validation/freeze/return/render operating guide. Missing model
results remain NOT_RUN, not zero or fabricated generalization evidence.
