# P01 Git Warning Correction and Completion - 2026-11-28

Existing authority: ADR-0045, P01 only. No new design decision. The owner supplied a FAIL wrapper
report whose Python/imports/pytest/snapshot component checks were all PASS. Saved pytest log:
266 passed in 44.72s. Git stderr warning triggered Stop before its actual exit code was recorded.
Independent Git exit: 0. Original verification JSON remains unchanged and retains its FAIL status.

Fixed tools/verify_p01.ps1 to use tools/p01_native.ps1. Added five real PowerShell regressions.
First helper test failed because local LASTEXITCODE shadowed the native result; corrected global
capture and retained launch/log failures. Retry: all five PASS, including real whitespace exit 3.
No Python source changed after the owner's passing suite. Full corrected wrapper replay NOT_RUN.
Cumulative completion.json PASS uses the saved Python evidence and independent native/Git checks;
it does not rename or alter the original failed run. No additional Python suite rerun was needed.

## protocol

```powershell
Get-Content agent_docs/session_protocol.md -Raw
```

Actual result: exit 0.

## current

```powershell
Get-Content agent_docs/current_task.md -Tail 30
```

Actual result: exit 0.

## history

```powershell
Get-Content agent_docs/changelog.md -TotalCount 37
```

Actual result: exit 0.

## milestones

```powershell
Get-Content agent_docs/milestone_log.md -Tail 12
```

Actual result: exit 0.

## inspect

```powershell
Get-Content CLAUDE.md -TotalCount 17; Get-Content tools/verify_p01.ps1 -Raw; Get-ChildItem -LiteralPath work/full_v1/foundation -Directory | Where-Object Name -Like 'verification_*' | Sort-Object Name -Descending | Select-Object -First 3 -ExpandProperty FullName; Get-Content PROGRESS.md -TotalCount 15; Get-Content agent_docs/open_questions.md -TotalCount 12
```

Actual result: exit 0.

## latest

```powershell
Get-Content work/full_v1/foundation/verification_20261128T215430580/pytest.log -Tail 6; Get-Content work/full_v1/foundation/verification_20261128T215430580/snapshot.log -TotalCount 16; Get-Content work/full_v1/foundation/verification_20261128T215430580/verification.json -Raw; Get-Content tools/snapshot_p01_review.ps1 -TotalCount 20; Get-Content work/full_v1/foundation/verification_20261128T215430580/source_snapshot.json -TotalCount 14
```

Actual result: exit 0.
Owner suite log confirms 266 passed/44.72s, component PASS statuses and 98-file Python snapshot PASS.

## git_probe

```powershell
$ErrorActionPreference='Stop'; $savedPreference=$ErrorActionPreference; try { $ErrorActionPreference='Continue'; $captured=@(& git diff --check 2>&1); $nativeCode=$LASTEXITCODE } finally { $ErrorActionPreference=$savedPreference }; [PSCustomObject]@{git_exit=$nativeCode;output_lines=$captured.Count;first_line=($captured | Select-Object -First 1 | Out-String).Trim();restored_preference=$ErrorActionPreference} | ConvertTo-Json -Compress; if($nativeCode -ne 0){throw 'Git diff --check actually failed'}
```

Actual result: exit 0.
Git exit 0 with nine warning lines; ErrorActionPreference restored to Stop.

## native_tests

```powershell
$ErrorActionPreference='Stop'; foreach($p in @('tools/p01_native.ps1','tools/test_p01_native.ps1','tools/verify_p01.ps1')){$errs=$null;$toks=$null;[void][System.Management.Automation.Language.Parser]::ParseFile((Join-Path (Get-Location) $p),[ref]$toks,[ref]$errs);if($errs.Count){$errs|Format-List;throw ('Parse failure: '+$p)}}; powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/test_p01_native.ps1; if($LASTEXITCODE -ne 0){throw 'Native regressions failed'}
```

Actual result: process yielded and was polled.
Initial regression process later exited 1: no exit code observed due local automatic-variable shadow. Corrected before retry.

## native_retry

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/test_p01_native.ps1; if($LASTEXITCODE -ne 0){throw 'Native regressions failed'}
```

Actual result: process yielded and was polled.
Completion poll exited 0; five native regressions PASS. Nonzero exit 7 and real whitespace exit 3 preserved.

## builder_read

```powershell
Get-Content tools/snapshot_p01_review.ps1 -Raw
```

Actual result: exit 0.

## current_source

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File work/full_v1/foundation/completion_20261128/build_source.ps1; if($LASTEXITCODE -ne 0){throw 'Current source snapshot failed'}
```

Actual result: process yielded and was polled.
Completion poll exited 0. Fresh current source archive: 100 payloads, all archive payload hashes verified.

## closure

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File work/full_v1/foundation/completion_20261128/complete.ps1; if($LASTEXITCODE -ne 0){throw 'Cumulative P01 verification failed'}
```

Actual result: process yielded and was polled.
Completion poll exited 0; cumulative acceptance PASS, protected inputs/source proof verified, original report unchanged. Full wrapper replay explicitly NOT_RUN.

## next_scope

```powershell
Get-Content research/design_proposals/06_full_dataset_kaggle_execution_plan.md | Select-Object -Skip 188 -First 29; Get-Content agent_docs/constitution.md -TotalCount 22; Get-Content agent_docs/full_dataset_workflow_requirements.md -TotalCount 14
```

Actual result: exit 0.

## registry

```powershell
$ErrorActionPreference='Stop'; $path='work/registry.csv'; $rows=@(Import-Csv -LiteralPath $path); if(@($rows | Where-Object run_id -eq 'P01_COMPLETE_20261128T155521').Count){throw 'P01 completion already registered'}; $done=Get-Content -LiteralPath work/full_v1/foundation/completion_20261128/completion.json -Raw | ConvertFrom-Json; if($done.status -ne 'PASS'){throw 'Cumulative checks have not passed'}; $source=Get-Content -LiteralPath work/full_v1/foundation/completion_20261128/P01_SOURCE_2026-11-28.json -Raw | ConvertFrom-Json; $values=@{}; foreach($name in $rows[0].PSObject.Properties.Name){$values[$name]=''}; $values.run_id='P01_COMPLETE_20261128T155521'; $values.model='engineering_checks'; $values.git_commit=$source.code.commit; $values.metrics=(@{python_environment='PASS';owner_pytest_passed=$done.owner_pytest_passed;owner_pytest_seconds=$done.owner_pytest_seconds;native_regressions_passed=$done.native_regressions_passed;git_diff_check_exit_code=$done.git_diff_check_exit_code;protected_hashes=$done.protected_hashes;source_files=$done.current_source_files;full_wrapper_postfix_rerun=$done.full_wrapper_postfix_rerun} | ConvertTo-Json -Compress); $values.status='ENGINEERING_CHECKS_PASS_CUMULATIVE'; $values.finished_utc=$done.created_utc; $values.notes=('Original owner wrapper FAIL preserved; Python suite passed and native/Git correction independently checked. Current source SHA-256 '+$done.current_source_sha256+'. Dirty=true; no ML results.'); $ordered=[ordered]@{}; foreach($name in $rows[0].PSObject.Properties.Name){$ordered[$name]=$values[$name]}; $csv=@([PSCustomObject]$ordered | ConvertTo-Csv -NoTypeInformation); $p=(Join-Path (Get-Location) $path); $prefix=if([IO.File]::ReadAllText($p).EndsWith("`n")){''}else{"`n"}; [IO.File]::AppendAllText($p,$prefix+$csv[1]+"`n",(New-Object Text.UTF8Encoding($false))); [PSCustomObject]@{registry_rows=@(Import-Csv -LiteralPath $path).Count;status=$values.status;current_source_files=$done.current_source_files} | ConvertTo-Json -Compress
```

Actual result: exit 0.
Six total rows: three report/documentation rows and three engineering attempts; zero new ML experiment rows. Prior CSV bytes preserved.

## Cumulative proof and source snapshot

Final static readback:
```powershell
$ErrorActionPreference='Stop'; . ./tools/p01_native.ps1; $base='work/full_v1/foundation/completion_20261128'; $done=Get-Content -LiteralPath ($base+'/completion.json') -Raw | ConvertFrom-Json; $owner='work/full_v1/foundation/verification_20261128T215430580/verification.json'; if((Get-FileHash -LiteralPath $owner -Algorithm SHA256).Hash.ToLowerInvariant() -ne $done.original_owner_report_sha256){throw 'Original owner report changed'}; Add-Type -AssemblyName System.IO.Compression; $stream=[IO.File]::OpenRead((Join-Path (Get-Location) ($base+'/P01_SOURCE_2026-11-28.zip'))); try{$zip=New-Object IO.Compression.ZipArchive($stream,[IO.Compression.ZipArchiveMode]::Read,$true); try{$reader=New-Object IO.StreamReader($zip.GetEntry('CODE_SNAPSHOT.json').Open());try{$m=$reader.ReadToEnd()|ConvertFrom-Json}finally{$reader.Dispose()};$n=0;foreach($p in $m.files.PSObject.Properties){if((Get-FileHash -LiteralPath $p.Name -Algorithm SHA256).Hash.ToLowerInvariant() -ne $p.Value.transport_sha256){throw ('Current source changed: '+$p.Name)};$n++};if($n -ne $done.current_source_files){throw 'Source count mismatch'}}finally{$zip.Dispose()}}finally{$stream.Dispose()}; $git=Invoke-P01Native -FilePath git -ArgumentList @('diff','--check') -LogPath ($base+'/final_git_diff_check.log'); if($git.ExitCode -ne 0){throw 'Whitespace check failed'}; [PSCustomObject]@{source_payloads_match_live=$n;git_exit=$git.ExitCode;original_owner_report='unchanged';cumulative_status=$done.status;owner_pytest_passed=$done.owner_pytest_passed;native_tests_passed=$done.native_regressions_passed;registry_rows=@(Import-Csv work/registry.csv).Count} | ConvertTo-Json -Compress
```
Actual result: exit 0. All 100 source payloads match live files; Git exit 0; original owner report
unchanged; cumulative PASS references 266 owner pytest passes and five native regression passes.
Six registry rows preserved/recorded, no new ML run. Full wrapper replay remains NOT_RUN.

- completion.json: work/full_v1/foundation/completion_20261128/completion.json.
- Original owner report byte SHA-256: 83aab91b97182ba29119cfe4f7f680509d9cfc0e3e800736386e3bbb1e10c4aa.
- Current source archive SHA-256: 6b454c58214d47d3ab01d0be14bf28860d20d49e45f933f8fadf70f684782aaf.
- Canonical current source digest: 190e099bce1fbd1792ce57bcd0ed5788f2360a20f3661a17e73735189fb6da75.
- Current source payload count: 100.
- Original owner report status: FAIL, kept unchanged. Cumulative acceptance: PASS.
- Native regressions: five PASS; original Python suite: 266 PASS; actual Git check: exit 0.

The ignored completion build script reuses the existing PowerShell/.NET source-snapshot collector
with a new output root and source-only categories. Its receipt records builder/code/payload hashes.
Owner Python sources/configs match their passing run's archive; only verify_p01.ps1 changed among
its payloads, with two new PS helpers covered by native tests. No dependency or Git configuration
changed, and no staging, commit, push, model/data download, upload, video copy, review, extraction,
real-data training/inference or held-out scoring was performed.

## Exact cumulative proof script

```powershell
$ErrorActionPreference="Stop"
$root=(Get-Location).Path
$out=Join-Path $root "work/full_v1/foundation/completion_20261128"
$ownerDir=Join-Path $root "work/full_v1/foundation/verification_20261128T215430580"
$ownerPath=Join-Path $ownerDir "verification.json"
$ownerHash=(Get-FileHash -LiteralPath $ownerPath -Algorithm SHA256).Hash.ToLowerInvariant()
$owner=Get-Content -LiteralPath $ownerPath -Raw | ConvertFrom-Json
foreach($name in @("python_launch","environment","pytest","source_snapshot")){
    $c=@($owner.checks | Where-Object name -eq $name)
    if($c.Count -ne 1 -or $c[0].status -ne "PASS" -or $c[0].exit_code -ne 0){throw ("Owner check not passed: "+$name)}
}
foreach($c in $owner.checks){
    if($c.name -like "unchanged:*"){
        $rel=$c.name.Substring("unchanged:".Length)
        if($c.status -ne "PASS" -or (Get-FileHash -LiteralPath (Join-Path $root $rel) -Algorithm SHA256).Hash -ne $c.sha256_before){throw ("Protected input mismatch: "+$rel)}
    }
}
$summary=Get-Content -LiteralPath (Join-Path $ownerDir "pytest.log") -Tail 1
if($summary -notmatch '^(\d+) passed in ([\d.]+)s$'){throw "Unexpected saved pytest summary"}
$passed=[int]$Matches[1]; $seconds=[double]$Matches[2]
$nativePath=Join-Path $root "work/full_v1/foundation/native_checks_20261128T220029794/native_checks.json"
$native=Get-Content -LiteralPath $nativePath -Raw | ConvertFrom-Json
if($native.status -ne "PASS" -or $native.checks.Count -ne 5 -or @($native.checks | Where-Object status -ne "PASS").Count){throw "Native regressions not passed"}
. (Join-Path $root "tools/p01_native.ps1")
$git=Invoke-P01Native -FilePath "git" -ArgumentList @("diff","--check") -LogPath (Join-Path $out "git_diff_check.log")
if($git.ExitCode -ne 0){throw "Git whitespace check failed"}
Add-Type -AssemblyName System.IO.Compression
$receipt=Get-Content -LiteralPath (Join-Path $ownerDir "source_snapshot.json") -Raw | ConvertFrom-Json
$oldZip=Join-Path $ownerDir "source_snapshot.zip"
if((Get-FileHash -LiteralPath $oldZip -Algorithm SHA256).Hash.ToLowerInvariant() -ne $receipt.snapshot_sha256){throw "Owner source archive hash mismatch"}
$stream=[IO.File]::OpenRead($oldZip)
try{
    $zip=New-Object IO.Compression.ZipArchive($stream,[IO.Compression.ZipArchiveMode]::Read,$true)
    try{
        $reader=New-Object IO.StreamReader($zip.GetEntry("CODE_SNAPSHOT.json").Open())
        try{$manifest=$reader.ReadToEnd() | ConvertFrom-Json}finally{$reader.Dispose()}
        $changed=@()
        foreach($p in $manifest.files.PSObject.Properties){
            $file=Join-Path $root $p.Name
            if((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant() -ne $p.Value.transport_sha256){
                $changed+=$p.Name
                if($p.Name -ne "tools/verify_p01.ps1"){throw ("Previously tested source changed: "+$p.Name)}
            }
        }
    }finally{$zip.Dispose()}
}finally{$stream.Dispose()}
$current=Get-Content -LiteralPath (Join-Path $out "P01_SOURCE_2026-11-28.json") -Raw | ConvertFrom-Json
$currentZip=Join-Path $out "P01_SOURCE_2026-11-28.zip"
if((Get-FileHash -LiteralPath $currentZip -Algorithm SHA256).Hash.ToLowerInvariant() -ne $current.snapshot_sha256){throw "Current source archive hash mismatch"}
$delta=@{}
foreach($rel in @("tools/verify_p01.ps1","tools/p01_native.ps1","tools/test_p01_native.ps1")){
    $delta[$rel]=(Get-FileHash -LiteralPath (Join-Path $root $rel) -Algorithm SHA256).Hash.ToLowerInvariant()
}
if((Get-FileHash -LiteralPath $ownerPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $ownerHash){throw "Original owner report was modified"}
$report=@{
    schema="bdsl-p01-cumulative-acceptance-v1"; created_utc=[DateTime]::UtcNow.ToString("o"); status="PASS"
    evidence="Saved owner Python checks plus independently executed PowerShell/Git checks; original failed wrapper report preserved."
    owner_report="verification_20261128T215430580/verification.json";original_owner_report_status=$owner.status
    original_owner_report_sha256=$ownerHash; owner_pytest_passed=$passed;owner_pytest_seconds=$seconds
    python_environment="PASS";python_source_snapshot="PASS";native_regressions_passed=$native.checks.Count
    git_diff_check_exit_code=$git.ExitCode;protected_hashes="PASS"
    changed_previously_tested_source=$changed;tested_powershell_delta_sha256=$delta
    python_sources_unchanged_after_owner_suite=$true;full_wrapper_postfix_rerun="NOT_RUN"
    current_source_archive="P01_SOURCE_2026-11-28.zip";current_source_files=$current.file_count
    current_source_sha256=$current.snapshot_sha256;current_source_content_sha256=$current.code_content_sha256
    new_ml_runs=0;next="P02 only after owner go"
}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $out "completion.json") -Encoding UTF8
$report | ConvertTo-Json -Depth 8
```
