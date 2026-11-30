# Overnight extraction recovery command/evidence ledger

Date: 2026-11-29, Asia/Dhaka. Root D:/sign_avatar_cse498r. Existing bulk authorisation applies.

## Read-only diagnosis

Read AGENTS/current task/changelog/milestones/open questions; listed the requested operator and
full_v1 directories. Inspected latest 20261129T004353020 logs, P03/P04 step JSON, timing/failure
CSVs, current extractor/common/packager/operator/native helpers, configuration and last source ZIP.

MEASURED 310 owner tests passed in 49.60s; full manifest/split complete, no conflicting per-hash
normalized labels. Counted 1,103 SHA-named NPZ files, one generated request JSON excluded. Final
operator verification.json/data freeze absent; inventory CSV still contains benchmark entries only.
Filtered Get-Process returned no extraction Python process. Agent Python retry failed uv child
spawn, permission denied (error 5); no permission bypass attempted.

Get-CimInstance Win32_OperatingSystem was denied. Bounded Get-WinEvent System query succeeded:
redacted event ID41 unclean reboot 02:59:04 local, EventLog startup 02:59:16; another ID41 near
04:02. Last feature save 02:58:35 local. Underlying reboot cause UNKNOWN. Tracked reports do not
copy computer/account identifiers from raw event messages.

Import-Csv timing summary: 1,101 rows, sum 7,710.8869s, mean 7.00353s; zero saved failure rows.
2,353 missing files extrapolate to ESTIMATE 4.5776h at unchanged speed, excluding later phases.
Get-FileHash confirms original/paired workbook and old k400 split/final-lock hashes unchanged.
108 .py/.yaml/.yml payloads compared with last source ZIP, zero differences. Required dependency
distribution metadata found, including matplotlib; metadata is not a new import test. A pytest_tmp
directory listing was denied and not bypassed.

## New helper commands actually exercised

```powershell
& .\tools\audit_full_v1_features.ps1
& .\tools\test_full_feature_audit.ps1
& .\tools\start_full_v1_background.ps1 -DryRun
& .\tools\status_full_v1.ps1
```

Audit: all 1,103 files/128,528 frames PASS; schema, finite values, flags, timestamps, four extraction
source fingerprints, ZIP CRC32 checked. Final report audit_20261129T082246702/feature_audit.json.
Initial Node lookup selected two executables; corrected to First 1. Initial fixture lookup omitted
the timestamp T; corrected. These errors did not change original features. Five copied-derived
fixture checks PASS: valid, truncated ZIP, NaN, bad CRC and original feature unchanged. Final fixture
report audit_tests_20261129T082308014/checks.json. Fixtures remain under ignored recovery work.

Parser.ParseFile checks passed for operator/audit/launcher/status/test helpers. DryRun starts no
process or power request; status reports 1,103/3,456 and no recorded active job. Separate native
SetThreadExecutionState request/release checks both succeeded; request immediately released, no
persistent power-plan change. Semantics verified against official Microsoft documentation.

## Edits and limits

Added read-only audit, fixture tests, background launcher, read-only progress monitor. Operator gains
ResumeAndPackage, before_resume timing/failure copies, immediate live_status.json and scoped
KeepAwake. Pairing/manifest/split/benchmark are skipped only after completed-stage evidence checks;
the extractor itself is untouched, preserving feature version and completed files. No scheduler or
startup service created. Actual resumed background execution remains NOT_STARTED on agent.

Wrote redacted recovery_assessment.json beside old logs, retaining the missing final report as
missing. Updated tracking/current guide, mirrored README and rebuilt hashed code/notebook handoff;
latest archive identity is in work/export/full_v1/LATEST_CODE_BUNDLE.json. An initial documentation
patch had an outdated context line and was corrected; it made no source-data/feature mutation.
git diff --check exits zero with existing CRLF warnings. Registry additions are engineering-only,
with no invented model seeds/checkpoints/scores. No install/download/upload/commit/push, source
video copying or new final evaluation occurred.

Next normal-owner-terminal command: tools/start_full_v1_background.ps1. Monitor status_full_v1.ps1.
Background launch, full extraction/QC/preprocess/package, Kaggle training/metrics/VRM outputs remain
actual dependent work; the code/notebook handoff is not the completed feature-upload dataset.

## Final handoff checks

- Repeated launcher DryRun after selecting the current running PowerShell executable: PASS,
  starts_process false, changes_sleep_settings false. No real background process was started.
- Parser.ParseFile: all six updated/new PowerShell helpers PASS. status_full_v1.ps1 confirmed
  1,103 saved files, 2,353 remaining, no background process, no final report/freeze.
- export_full_code_bundle.ps1: 144 payload hashes PASS, 433,964 bytes. Final ZIP:
  work/export/full_v1/BDSL_FULL_V1_CODE_NOTEBOOKS_20261129T082854996.zip.
  SHA-256: 492975808edf641ce47d1a2cd2becf9b5429e1b281c1faca8bba5645de70efd9.
- git rev-parse HEAD: 2c20c428129d7c59f673074466242eaf5377143e. Two engineering-only
  registry records appended; Import-Csv row count 12. Existing model records untouched.
