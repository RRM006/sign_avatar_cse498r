# Focused regression checks for older live jobs, stale PIDs and exclusive operator handles.
[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
. (Join-Path $PSScriptRoot 'full_v1_operator_state.ps1')
$fixture=Join-Path $root ('work/full_v1/recovery/operator_tests_'+(Get-Date -Format 'yyyyMMddTHHmmssfff'))
$base=Join-Path $fixture 'work/full_v1/operator'
$old=Join-Path $base '20261129T000000000'
$new=Join-Path $base '20261231T230000000'
New-Item -ItemType Directory -Path $old,$new -Force|Out-Null
$birth=(Get-Process -Id $PID).StartTime.ToUniversalTime().ToString('o')
$live=@{pid=$PID;process_started_utc=$birth;state='RUNNING';step='extract_full';action='ResumeAndPackage'}
$live|ConvertTo-Json|Set-Content -LiteralPath (Join-Path $old 'live_status.json') -Encoding UTF8
@{status='FAIL';error='fixture file-lock failure'}|ConvertTo-Json|Set-Content -LiteralPath (Join-Path $new 'verification.json') -Encoding UTF8
$checks=@()
$snapshot=Get-FullV1OperatorSnapshot -Root $fixture
if(@($snapshot.active).Count -ne 1 -or $snapshot.selected.folder -ne $old){throw 'Older active operator was hidden by newer FAIL'}
$checks+=@{name='older_active_preferred_over_newer_failed';status='PASS'}
$blocked=$false
try{Assert-FullV1OperatorIdle -Root $fixture}catch{if($_.Exception.Message -match 'already running'){$blocked=$true}else{throw}}
if(-not $blocked){throw 'Duplicate guard did not reject live job'}
$checks+=@{name='duplicate_guard_rejects_existing_job';status='PASS'}
$live.process_started_utc=([datetime]$birth).AddHours(-1).ToString('o')
$live|ConvertTo-Json|Set-Content -LiteralPath (Join-Path $old 'live_status.json') -Encoding UTF8
if(@((Get-FullV1OperatorSnapshot -Root $fixture).active).Count){throw 'Reused/stale PID accepted'}
$checks+=@{name='stale_process_birth_rejected';status='PASS'}
$live.process_started_utc=$birth
$live|ConvertTo-Json|Set-Content -LiteralPath (Join-Path $old 'live_status.json') -Encoding UTF8
@{status='PASS'}|ConvertTo-Json|Set-Content -LiteralPath (Join-Path $old 'verification.json') -Encoding UTF8
if(@((Get-FullV1OperatorSnapshot -Root $fixture).active).Count){throw 'Completed operator reported active'}
$checks+=@{name='completed_job_not_active';status='PASS'}
if((Get-FullV1OperatorSnapshot -Root $fixture).selected.folder -ne $old){throw 'Latest completion hidden by newer folder with older failure'}
$checks+=@{name='latest_completion_preferred_over_folder_name';status='PASS'}
$lockPath=Join-Path $fixture 'fixture.lock'
$handle=[IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
try{
    $blocked=$false
    try{$other=[IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None);$other.Dispose()}catch [IO.IOException]{$blocked=$true}
    if(-not $blocked){throw 'Exclusive OS file handle allowed a second writer'}
}finally{$handle.Dispose()}
$other=[IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None);$other.Dispose()
$checks+=@{name='exclusive_lock_blocks_and_releases';status='PASS'}
'{'|Set-Content -LiteralPath (Join-Path $old 'live_status.json') -Encoding UTF8
$blocked=$false
try{Assert-FullV1OperatorIdle -Root $fixture}catch{if($_.Exception.Message -match 'Cannot safely determine'){$blocked=$true}else{throw}}
if(-not $blocked){throw 'Unreadable state was treated as safe to launch'}
$checks+=@{name='unreadable_state_prevents_unsafe_launch';status='PASS'}
$report=@{schema='bdsl-operator-state-regression-v1';checks=$checks;status='PASS';actual_operator_started=$false;fixture=$fixture}
$report|ConvertTo-Json -Depth 6|Set-Content -LiteralPath (Join-Path $fixture 'checks.json') -Encoding UTF8
$report|ConvertTo-Json -Depth 6
