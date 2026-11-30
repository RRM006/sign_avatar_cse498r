# P00-P16 continuation and actual manifest failure ledger

Date: 2026-11-29, Asia/Dhaka. Working root D:/sign_avatar_cse498r.
Scope: finish all remaining authorised P00-P16 work, clarified by the owner after the P16-guide
request. No new design decision or ADR. Do not confuse source/package instructions with actual runs.

## Initial P16 guide work

Read current_task.md, README_KAGGLE.md, run_full_v1.ps1, proposal 06 P16 section, latest successful
owner verification/pytest evidence, current CLI/packager and versions/full_v1 directory listing.
Checked primary Kaggle notebook/dataset documentation and staff advanced-save-options announcement.
Wrote P16_COMPLETE_KAGGLE_GUIDE.md and mirrored it into the packaged README_KAGGLE.md.

Created P16_KAGGLE_GUIDE_AND_NOTEBOOKS_20261129T002401353.zip using PowerShell/.NET:
MEASURED 13 payload files, ten notebooks, 48,024 bytes, all archived payload sizes/SHA-256 verified.
ZIP SHA-256 da3cb55f901d00fd3af49d3114b9a39b07d94524d4c214331fc571d063fc2f60.
This is an instructions/notebook handoff, not a feature dataset; no Kaggle session was operated.

## Newly discovered owner execution

Read-only commands after scope clarification:

```powershell
Get-ChildItem work/full_v1/operator -Directory | Sort-Object Name -Descending | Select-Object -First 5 -ExpandProperty FullName
Get-ChildItem versions/full_v1 -Name
Test-Path -LiteralPath versions/full_v1/data/DATA_FREEZE.json
Get-Process -Name python,pythonw -ErrorAction SilentlyContinue | Select-Object Id,ProcessName,CPU,StartTime
Get-Content -Raw work/export/full_v1/LATEST_P16_HANDOFF.json
& .\.venv\Scripts\python.exe -c "import sys; print(sys.version); print(sys.executable)"
Get-Content -Raw work/full_v1/operator/20261129T001658703/verification.json
Get-ChildItem work/full_v1/operator/20261129T001658703 -File
Get-ChildItem versions/full_v1/data -File
Get-Content -Raw versions/full_v1/state/steps/P02.json
Get-Content -Raw work/full_v1/operator/20261129T001658703/06_manifest.log
Get-Content work/full_v1/operator/20261129T001658703/02_pytest.log -Tail 2
Get-Content -Raw work/full_v1/operator/20261129T001658703/05_pairs.log
Get-Content -Raw src/bdsl/io.py
Get-Content -Raw src/bdsl/full/data.py
Get-Content -Raw tests/test_io.py
Get-Content tests/test_full_study.py -Tail 25
Get-Content src/bdsl/data/video.py -TotalCount 100
```

MEASURED actual owner Prepare: 304 tests PASS in 47.35s, actual pairs PASS, manifest exit two.
Exact error: WinError 5 access denied replacing `.manifest_cache.json.11344.tmp` with
`manifest_cache.json`. Original and paired workbook/old split/final-lock hashes unchanged.
P02 actual counts: 5,010 rows, 1,548 expanded/3,462 same_as_gloss, 3,378 normalized unique glosses.
No Python processes were returned in the filtered process check. Agent Python retry still failed
uv child spawn, permission denied (os error 5); full extraction was not started by the agent.

PowerShell parsed the cache JSON and counted MEASURED 1,342 records; Get-Item returned Archive,
IsReadOnly false and length 668,512 bytes. It was not edited, deleted or replaced during repair.
Exact cause of the replacement denial remains UNKNOWN; no antivirus/ACL/other-process diagnosis
is fabricated from the code alone. Checked official Python os.replace docs and Microsoft Win32
error-code references before selecting bounded Windows-specific retry cases.

## Edits and checks

- apply_patch: shared atomic writer retries Win32 replacement codes 5/32/33, bounded backoff;
  destination is preserved until replacement succeeds, permanent errors remain failures.
- apply_patch: batch manifest cache checkpoints after 25 newly probed videos plus normal completion/
  unreadable-video boundaries, while retaining existing resume checks.
- apply_patch: six new regression cases in test_io.py/test_full_study.py. NOT_RUN after patch.
- apply_patch: PrepareAndPackage operator action, full P00-P16 status report and tracking updates.
- PowerShell/.NET file write: mirror complete current P16 guide into README_KAGGLE.md.
- PowerShell Parser.ParseFile: run_full_v1.ps1 and export_full_code_bundle.ps1, zero parse errors;
  explicitly checked that PrepareAndPackage appears in the operator.
- Get-FileHash: four protected workbook/historical-lock hashes unchanged; saved
  operator/20261129T001658703/post_patch_protected_hashes.json.
- tools/export_full_code_bundle.ps1: MEASURED 139 current code/config/test/viewer/notebook/guide
  payloads, 419,976 bytes, all archived payload sizes/hashes PASS. ZIP:
  BDSL_FULL_V1_CODE_NOTEBOOKS_20261129T003142016.zip, SHA-256
  b42645df127839797b65e59c8e1642a7f0efc0bb53006294c544f2fe213dcf30.
- git diff --check: exit zero; existing CRLF warnings only.
- Reread LATEST_CODE_BUNDLE.json; state/steps contains P02.json only, data freeze Test-Path false.

New Python tests/actual manifest recovery/full features/training/Kaggle playback are not yet PASS.
Prior owner passing tests remain historical evidence for the pre-patch source, not this new patch.
No installation/download/upload, source-video copying, Git commit/push or final scoring occurred.

## Next concrete operation

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\run_full_v1.ps1 -Action PrepareAndPackage
```

This runs new tests, resumes cached audit and performs all local preparation/package operations
in dependency order. It stops on real failures. Actual runtime/feature-package outcome is UNKNOWN.
The technical owner-terminal handoff is necessary because the assistant's Python child is denied;
another per-part approval is not required.
