# P01 local verification only. No install, download, data extraction or Git mutation.
[CmdletBinding()]
param(
    [string]$PythonPath = "",
    [switch]$FocusedOnly
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "p01_native.ps1")
$projectRoot = Split-Path -Parent $PSScriptRoot
if (-not $PythonPath) { $PythonPath = Join-Path $projectRoot ".venv/Scripts/python.exe" }
$stamp = Get-Date -Format "yyyyMMddTHHmmssfff"
$runRoot = Join-Path $projectRoot ("work/full_v1/foundation/verification_" + $stamp)
New-Item -ItemType Directory -Path $runRoot -Force | Out-Null
$logPath = Join-Path $runRoot "commands.log"
$checks = New-Object System.Collections.Generic.List[object]
$protected = @(
    "dataset/initial_dataset/FinalSheet2.xlsx",
    "work/paired_dataset/FinalSheet2_paired.xlsx",
    "versions/k400/data/SPLIT_LOCK.json",
    "versions/k400/outputs/FINAL_TEST_LOCK.json"
)
$before = @{}
foreach ($rel in $protected) {
    $p = Join-Path $projectRoot $rel
    if (Test-Path -LiteralPath $p) { $before[$rel] = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash }
}
$oldPythonPath = $env:PYTHONPATH
$oldBytecode = $env:PYTHONDONTWRITEBYTECODE
$pushed = $false
$failure = $null
try {
    Push-Location -LiteralPath $projectRoot
    $pushed = $true
    $env:PYTHONPATH = @((Join-Path $projectRoot "src"), (Join-Path $projectRoot "versions/k400/src"),
        (Join-Path $projectRoot "tests"), $oldPythonPath) -join [IO.Path]::PathSeparator
    $env:PYTHONDONTWRITEBYTECODE = "1"
    "Python: $PythonPath" | Add-Content -LiteralPath $logPath
    $launchOutput = & $PythonPath -c "import sys; print(sys.executable); print(sys.version)" 2>&1
    $launchCode = $LASTEXITCODE
    $launchOutput | Out-String | Add-Content -LiteralPath $logPath
    $checks.Add(@{ name="python_launch"; exit_code=$launchCode; status=$(if ($launchCode -eq 0) {"PASS"} else {"FAIL"}) })
    if ($launchCode -ne 0) { throw "Existing Python could not launch; no package install attempted." }

    $envReport = Join-Path $runRoot "env_report.json"
    $commandArgs = @("-m", "bdsl.full", "env-check", "--project-root", $projectRoot, "--out", $envReport)
    ("Python " + ($commandArgs -join " ")) | Add-Content -LiteralPath $logPath
    & $PythonPath @commandArgs 2>&1 | Tee-Object -FilePath (Join-Path $runRoot "env_stdout.log")
    $envCode = $LASTEXITCODE
    $checks.Add(@{ name="environment"; exit_code=$envCode; status=$(if ($envCode -eq 0) {"PASS"} else {"FAIL"}) })

    $commandArgs = @("-m", "pytest", "-q", "--basetemp", (Join-Path $runRoot "pytest_tmp"))
    if ($FocusedOnly) { $commandArgs += "tests/test_full_foundations.py" }
    ("Python " + ($commandArgs -join " ")) | Add-Content -LiteralPath $logPath
    & $PythonPath @commandArgs 2>&1 | Tee-Object -FilePath (Join-Path $runRoot "pytest.log")
    $testCode = $LASTEXITCODE
    $checks.Add(@{ name="pytest"; exit_code=$testCode; status=$(if ($testCode -eq 0) {"PASS"} else {"FAIL"}) })
    if ($testCode -ne 0) { throw "Pytest failed. Read pytest.log; no training/test dataset scoring was requested." }

    $snapshot = Join-Path $runRoot "source_snapshot.zip"
    $commandArgs = @("-m", "bdsl.full", "snapshot-code", "--project-root", $projectRoot, "--out", $snapshot)
    ("Python " + ($commandArgs -join " ")) | Add-Content -LiteralPath $logPath
    & $PythonPath @commandArgs 2>&1 | Tee-Object -FilePath (Join-Path $runRoot "snapshot.log")
    $snapshotCode = $LASTEXITCODE
    $checks.Add(@{ name="source_snapshot"; exit_code=$snapshotCode; status=$(if ($snapshotCode -eq 0) {"PASS"} else {"FAIL"}) })
    if ($snapshotCode -ne 0) { throw "Snapshot or its independent archive verification failed." }

    "git diff --check" | Add-Content -LiteralPath $logPath
    $gitResult = Invoke-P01Native -FilePath "git" -ArgumentList @("diff", "--check") -LogPath (Join-Path $runRoot "git_diff_check.log")
    $diffCode = $gitResult.ExitCode
    $gitResult.Output | ForEach-Object { Write-Output $_ }
    $checks.Add(@{ name="git_diff_check"; exit_code=$diffCode; status=$(if ($diffCode -eq 0) {"PASS"} else {"FAIL"}) })
    if ($diffCode -ne 0) { throw "git diff --check failed." }
    if ($envCode -ne 0) { throw "Imports/device preflight failed; see env_report.json." }
}
catch {
    $failure = $_.Exception.Message
    $failure | Add-Content -LiteralPath $logPath
}
finally {
    if ($pushed) { Pop-Location }
    $env:PYTHONPATH = $oldPythonPath
    $env:PYTHONDONTWRITEBYTECODE = $oldBytecode
    foreach ($rel in $before.Keys) {
        $p = Join-Path $projectRoot $rel
        $same = (Test-Path -LiteralPath $p) -and ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -eq $before[$rel])
        $checks.Add(@{ name=("unchanged:" + $rel); status=$(if ($same) {"PASS"} else {"FAIL"}); sha256_before=$before[$rel] })
    }
    $bad = @($checks | Where-Object { $_.status -eq "FAIL" })
    $report = @{
        schema="bdsl-p01-verification-v1"; created_utc=[DateTime]::UtcNow.ToString("o")
        status=$(if ($failure -or $bad.Count) {"FAIL"} else {"PASS"})
        python=$PythonPath; focused_only=[bool]$FocusedOnly; checks=@($checks.ToArray()); error=$failure
        evidence="Engineering verification only; no research training or final-test evaluation."
    }
    $report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $runRoot "verification.json") -Encoding UTF8
    Write-Output ("Verification report: " + (Join-Path $runRoot "verification.json"))
}
if ($failure -or $bad.Count) { exit 2 }
exit 0
