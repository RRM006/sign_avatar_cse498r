# P01 Empty-B1 Logging Correction - 2026-11-28

Scope: repair actual failed verification under existing ADR-0045 P01 authorisation.
Saved owner full-suite result: 265 passed, one failed in 50.82s. Python and environment PASS.
Failure: test_overfit_one_clip_and_outputs, logger KeyError: mpjpe_body for empty safe B1 pool.

Implemented: normal error-key schema with NaN for unavailable B1; explicit unavailable/coverage log;
assertions in existing tests. Post-fix focused attempt failed before interpreter/pytest execution.
No passing rerun inferred. Earlier bundle v2 remains a historical pre-fix archive.

## protocol

```powershell
Get-Content agent_docs/session_protocol.md -Raw
```

Actual result: exit 0.

## current

```powershell
Get-Content agent_docs/current_task.md -Tail 45
```

Actual result: exit 0.

## history

```powershell
Get-Content agent_docs/changelog.md -TotalCount 44
```

Actual result: exit 0.

## milestones

```powershell
Get-Content agent_docs/milestone_log.md -Tail 18
```

Actual result: exit 0.

## logs

```powershell
Get-ChildItem -LiteralPath work/full_v1/foundation -Directory | Where-Object Name -Like 'verification_*' | Sort-Object Name -Descending | Select-Object -First 5 -ExpandProperty FullName; Get-Content tests/test_full_foundations.py -Raw; Get-Content tools/verify_p01.ps1 -Raw
```

Actual result: exit 0.

## failure

```powershell
Get-Content -LiteralPath work/full_v1/foundation/verification_20261128T213930353/pytest.log -Tail 190; Get-Content -LiteralPath work/full_v1/foundation/verification_20261128T213930353/verification.json -Raw; Get-Content -LiteralPath work/full_v1/foundation/verification_20261128T213930353/commands.log -Raw
```

Actual result: exit 0.
Saved owner log confirms 265 passed/one failed; no other pytest failure in its summary.

## status

```powershell
Get-Content CLAUDE.md -TotalCount 21; Get-Content src/bdsl/full/foundation.py -Raw; git status --short -- src tests tools; Get-Content PROGRESS.md -TotalCount 12
```

Actual result: exit 0.

## target

```powershell
Get-Content src/bdsl/models/train_gloss2motion.py -TotalCount 47; Get-Content src/bdsl/models/train_gloss2motion.py | Select-Object -Skip 225 -First 40; Get-Content src/bdsl/models/train_gloss2motion.py | Select-Object -Skip 393 -First 35; Get-Content src/bdsl/eval/motion_metrics.py | Select-Object -First 78; Get-Content tests/test_gloss2motion.py | Select-Object -Skip 139 -First 31
```

Actual result: exit 0.

## tracking

```powershell
Get-Content agent_docs/P01_IMPLEMENTATION_REPORT.md -TotalCount 18; Get-Content agent_docs/test_log.md -TotalCount 23; Get-Content work/registry.csv -Tail 3; Get-Content agent_docs/open_questions.md -TotalCount 18; Get-Content work/full_v1/foundation/verification_20261128T213930353/env_report.json -TotalCount 16
```

Actual result: exit 0.

## focused

```powershell
& .\.venv\Scripts\python.exe -m pytest -q tests/test_gloss2motion.py::test_overfit_one_clip_and_outputs tests/test_full_foundations.py::test_unavailable_training_baseline_reports_zero_coverage_without_fabricated_motion --basetemp work/full_v1/foundation/recheck_20261128_b1_empty
```

Actual result: exit 1.
uv trampoline failed to spawn Python child: permission denied (os error 5). No test executed.

## checks

```powershell
$ErrorActionPreference='Stop'; $recorded=Get-Content -LiteralPath work/full_v1/foundation/protected_inputs_before.json -Raw | ConvertFrom-Json; foreach($p in $recorded.PSObject.Properties){if((Get-FileHash -LiteralPath $p.Name -Algorithm SHA256).Hash.ToLowerInvariant() -ne $p.Value){throw ('Protected input changed: '+$p.Name)}}; git diff --check; if($LASTEXITCODE -ne 0){throw 'Whitespace check failed'}; Write-Output 'PROTECTED_INPUTS_AND_WHITESPACE_PASS'; git diff -- src/bdsl/models/train_gloss2motion.py tests/test_gloss2motion.py tests/test_full_foundations.py
```

Actual result: exit 0.
PROTECTED_INPUTS_AND_WHITESPACE_PASS; recorded source/paired/old-lock byte hashes match; git diff --check passed with existing checkout warnings.

## registry

```powershell
$ErrorActionPreference='Stop'; $path='work/registry.csv'; $rows=@(Import-Csv -LiteralPath $path); if(@($rows | Where-Object run_id -eq 'P01_OWNER_VERIFY_20261128T153930').Count){throw 'Owner verification already registered'}; $envReport=Get-Content -LiteralPath work/full_v1/foundation/verification_20261128T213930353/env_report.json -Raw | ConvertFrom-Json; $values=@{}; foreach($name in $rows[0].PSObject.Properties.Name){$values[$name]=''}; $values.run_id='P01_OWNER_VERIFY_20261128T153930'; $values.model='engineering_checks'; $values.git_commit=$envReport.code.commit; $values.metrics=(@{python_launch='PASS';environment='PASS';pytest_passed=265;pytest_failed=1;pytest_seconds=50.82;post_fix_tests='NOT_RUN_AGENT_LAUNCH_DENIED'} | ConvertTo-Json -Compress); $values.status='PYTEST_FAILED_FIX_APPLIED_RECHECK_PENDING'; $values.finished_utc='2026-11-28T15:40:30.1948718Z'; $values.notes='Saved owner verification_20261128T213930353. One-clip empty-B1 logger KeyError; corrected summary/logging and assertions. Owner rerun pending. Engineering fixtures only; no research training/test scores.'; $ordered=[ordered]@{}; foreach($name in $rows[0].PSObject.Properties.Name){$ordered[$name]=$values[$name]}; $csv=@([PSCustomObject]$ordered | ConvertTo-Csv -NoTypeInformation); $prefix=if([IO.File]::ReadAllText((Join-Path (Get-Location) $path)).EndsWith("`n")){''}else{"`n"}; [IO.File]::AppendAllText((Join-Path (Get-Location) $path),$prefix+$csv[1]+"`n",(New-Object Text.UTF8Encoding($false))); $patchHashes=@{}; foreach($p in @('src/bdsl/models/train_gloss2motion.py','tests/test_gloss2motion.py','tests/test_full_foundations.py')){$patchHashes[$p]=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}; $receipt=@{schema='bdsl-p01-b1-correction-v1';status='PATCHED_RECHECK_PENDING';created_utc=[DateTime]::UtcNow.ToString('o');source_hashes=$patchHashes;owner_run='verification_20261128T213930353';owner_pytest_passed=265;owner_pytest_failed=1;agent_post_fix='Interpreter launch denied; pytest NOT_RUN';protected_hashes='PASS';new_ml_runs=0}; $receipt | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath work/full_v1/foundation/p01_b1_logging_fix_2026-11-28.json -Encoding UTF8; [PSCustomObject]@{registry_rows=@(Import-Csv -LiteralPath $path).Count;status=$receipt.status;patch_files=$patchHashes.Count} | ConvertTo-Json -Compress
```

Actual result: exit 0.
Five registry rows, preserving prior entries; added engineering owner verification only, patch status pending rerun.

## Authoring and boundaries

Applied code/test changes with apply_patch. Initial tracking patch missed a wrapped/no-op context;
corrected patch succeeded. No new design decision/ADR, data mutation, research training/inference,
real held-out evaluation, installation, model/data download, upload, video copy, commit or push.
All test counts above are from the saved owner run before this fix, not assistant-run results.

Final readback:
```powershell
git diff --check; if($LASTEXITCODE -ne 0){throw 'Whitespace check failed'}; $row=@(Import-Csv -LiteralPath work/registry.csv | Where-Object run_id -eq 'P01_OWNER_VERIFY_20261128T153930'); if($row.Count -ne 1){throw 'Owner verification registry record mismatch'}; $text=Get-Content -LiteralPath src/bdsl/models/train_gloss2motion.py -Raw; if(-not $text.Contains('B1 {b1_body}') -or -not $text.Contains('dict.fromkeys(keys, float("nan"))')){throw 'Expected empty-B1 fix missing'}; Write-Output 'FIX_READBACK_AND_WHITESPACE_PASS'
```
Actual result: exit 0, FIX_READBACK_AND_WHITESPACE_PASS. This is static readback/whitespace only;
post-fix Python test pass/fail still awaits the owner's normal-PC verification run.
