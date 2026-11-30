# Actual Windows PowerShell regression tests; synthetic files only, no Python or Git mutations.
[CmdletBinding()]
param()
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "p01_native.ps1")
$root = Split-Path -Parent $PSScriptRoot
$stamp = Get-Date -Format "yyyyMMddTHHmmssfff"
$out = Join-Path $root ("work/full_v1/foundation/native_checks_" + $stamp)
New-Item -ItemType Directory -Path $out -Force | Out-Null
$checks = New-Object System.Collections.Generic.List[object]
$shell = (Get-Command powershell.exe -CommandType Application -ErrorAction Stop).Source

$r = Invoke-P01Native -FilePath $shell -ArgumentList @("-NoProfile","-Command","[Console]::Error.WriteLine('warning: synthetic P01 stderr'); exit 0") -LogPath (Join-Path $out "warning.log")
if ($r.ExitCode -ne 0 -or -not (($r.Output -join " ") -match "synthetic P01 stderr")) { throw "Stderr warning was lost or misclassified" }
$checks.Add(@{name="warning_with_exit_zero";status="PASS";exit_code=$r.ExitCode})

$r = Invoke-P01Native -FilePath $shell -ArgumentList @("-NoProfile","-Command","[Console]::Error.WriteLine('synthetic failure'); exit 7") -LogPath (Join-Path $out "failure.log")
if ($r.ExitCode -ne 7) { throw "Nonzero exit code was lost" }
$checks.Add(@{name="nonzero_exit_preserved";status="PASS";exit_code=$r.ExitCode})

$missingFailed = $false
try {
    [void](Invoke-P01Native -FilePath "P01_missing_executable_813b.exe" -LogPath (Join-Path $out "missing.log"))
}
catch { $missingFailed = $true }
if (-not $missingFailed) { throw "Missing executable did not fail" }
$checks.Add(@{name="missing_executable_fails";status="PASS"})

Push-Location -LiteralPath $root
try {
    $r = Invoke-P01Native -FilePath "git" -ArgumentList @("diff","--check") -LogPath (Join-Path $out "git_diff_check.log")
    if ($r.ExitCode -ne 0) { throw "Actual repository has a whitespace failure; inspect git_diff_check.log" }
    if ($ErrorActionPreference -ne "Stop") { throw "ErrorActionPreference was not restored" }
    $checks.Add(@{name="real_git_check_and_preference_restore";status="PASS";exit_code=$r.ExitCode})

    $clean = Join-Path $out "clean.txt"
    $bad = Join-Path $out "bad.txt"
    [IO.File]::WriteAllText($clean,"line`n",(New-Object Text.UTF8Encoding($false)))
    [IO.File]::WriteAllText($bad,"line `n",(New-Object Text.UTF8Encoding($false)))
    $r = Invoke-P01Native -FilePath "git" -ArgumentList @("diff","--no-index","--check","--",$clean,$bad) -LogPath (Join-Path $out "whitespace_failure.log")
    if ($r.ExitCode -eq 0 -or -not (($r.Output -join " ") -match "trailing whitespace")) { throw "Real whitespace error was not preserved" }
    $checks.Add(@{name="real_whitespace_error_still_fails";status="PASS";exit_code=$r.ExitCode})
}
finally { Pop-Location }
$report = @{
    schema="bdsl-p01-native-regression-v1";created_utc=[DateTime]::UtcNow.ToString("o")
    status="PASS";checks=@($checks.ToArray());evidence="PowerShell/native-process regressions only"
}
$report | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $out "native_checks.json") -Encoding UTF8
Write-Output ("Native regression report: " + (Join-Path $out "native_checks.json"))
$report | ConvertTo-Json -Depth 6
