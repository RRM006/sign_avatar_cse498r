# Owner-terminal launcher: independent hidden PowerShell, durable stdout/stderr, no task scheduler.
# Closing the launching terminal does not intentionally stop the separate process. Reboots still do.
[CmdletBinding()]
param([string]$PythonPath='',[switch]$DryRun)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
if(-not $PythonPath){$PythonPath=Join-Path $root '.venv/Scripts/python.exe'}
if(-not(Test-Path -LiteralPath $PythonPath)){throw 'Existing project Python executable is missing'}
. (Join-Path $PSScriptRoot 'full_v1_operator_state.ps1')
# Also detect foreground/older operators; the launcher receipt alone is insufficient.
Assert-FullV1OperatorIdle -Root $root
$last=Join-Path $root 'work/full_v1/recovery/background_latest.json'
if(Test-Path -LiteralPath $last){
    $previous=Get-Content -Raw -LiteralPath $last | ConvertFrom-Json
    $running=Get-Process -Id $previous.pid -ErrorAction SilentlyContinue
    if($running -and [Math]::Abs(($running.StartTime.ToUniversalTime()-[datetime]$previous.process_started_utc).TotalSeconds) -lt 3){
        throw ('The recorded full_v1 job is already running: PID '+$previous.pid)
    }
}
$shell=(Get-Process -Id $PID).Path
if(-not $shell -or [IO.Path]::GetFileName($shell) -notin @('powershell.exe','pwsh.exe')){
    $shell=(Get-Command powershell.exe -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
}
$arguments=@('-NoProfile','-File',(Join-Path $PSScriptRoot 'run_full_v1.ps1'),'-Action','ResumeAndPackage','-PythonPath',$PythonPath,'-KeepAwake')
# These are explicit file/enum/switch arguments, never an interpolated -Command script.
# Windows filenames cannot contain quotes; reject line breaks/quotes before quoting arguments.
foreach($argument in $arguments){if($argument -match '["\r\n]'){throw 'Unsafe native argument'}}
$commandLine=($arguments | ForEach-Object {'"'+$_+'"'}) -join ' '
if($DryRun){
    [PSCustomObject]@{status='DRY_RUN';executable=$shell;arguments=$arguments;working_directory=$root;
        starts_process=$false;changes_sleep_settings=$false} | ConvertTo-Json -Depth 5
    return
}
$stamp=Get-Date -Format 'yyyyMMddTHHmmssfff'
$logs=Join-Path $root ('work/full_v1/recovery/background_'+$stamp)
New-Item -ItemType Directory -Path $logs -Force | Out-Null
$process=Start-Process -FilePath $shell -ArgumentList $commandLine -WorkingDirectory $root -WindowStyle Hidden `
    -RedirectStandardOutput (Join-Path $logs 'console.log') -RedirectStandardError (Join-Path $logs 'errors.log') -PassThru
$record=[ordered]@{schema='bdsl-full-background-job-v1';pid=$process.Id;
    process_started_utc=$process.StartTime.ToUniversalTime().ToString('o');at=[DateTime]::UtcNow.ToString('o');
    action='ResumeAndPackage';console_log=(Join-Path $logs 'console.log');error_log=(Join-Path $logs 'errors.log');
    note='Separate owner-terminal process; resume existing features; no upload/training/final scoring'}
$record | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $last -Encoding UTF8
$record | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $logs 'launch.json') -Encoding UTF8
$record | ConvertTo-Json -Depth 5
Write-Output 'Job started. Check tools/status_full_v1.ps1. Keep the PC powered on; do not launch a duplicate job.'
