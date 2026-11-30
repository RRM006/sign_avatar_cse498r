# Read-only progress check. File counts are not full feature QC or model results.
[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
. (Join-Path $PSScriptRoot 'full_v1_operator_state.ps1')
$study=Join-Path $root 'versions/full_v1'
$stage=Get-Content -Raw -LiteralPath (Join-Path $study 'state/steps/P03_manifest.json') | ConvertFrom-Json
$features=@(Get-ChildItem -LiteralPath (Join-Path $study 'features/by_sha') -File | Where-Object {$_.Name -match '^[a-f0-9]{64}\.npz$'})
$snapshot=Get-FullV1OperatorSnapshot -Root $root
$selected=$snapshot.selected
if(-not $selected){throw 'No full_v1 operator log folders found'}
$verification=Join-Path $selected.folder 'verification.json'
$jobFile=Join-Path $root 'work/full_v1/recovery/background_latest.json'
$processRunning=$false
if(Test-Path -LiteralPath $jobFile){
    $job=Get-Content -Raw -LiteralPath $jobFile | ConvertFrom-Json
    $p=Get-Process -Id $job.pid -ErrorAction SilentlyContinue
    if($p){$processRunning=[Math]::Abs(($p.StartTime.ToUniversalTime()-[datetime]$job.process_started_utc).TotalSeconds) -lt 3}
}
$active=@($snapshot.active)
$result=[ordered]@{at=[DateTime]::UtcNow.ToString('o');saved_feature_files=$features.Count;
    expected_unique=$stage.unique_video_hashes;remaining=($stage.unique_video_hashes-$features.Count);
    operator_running=($active.Count -gt 0);active_operator_count=$active.Count;
    background_job_running=($active.Count -gt 0);recorded_background_job_running=$processRunning;
    process_field_note='background_job_running is a compatibility alias for any validated active operator';
    operator_folder=$selected.folder;
    final_operator_report_exists=(Test-Path -LiteralPath $verification);
    data_freeze_exists=(Test-Path -LiteralPath (Join-Path $study 'data/DATA_FREEZE.json'));
    training='NOT_STARTED_BY_THIS_OPERATOR';count_caution='Saved-file count only; the audit/QC verifies content'}
if($selected.live){$result['live_state']=$selected.live}
if($selected.report){$result['verification']=$selected.report}
$result['active_operators']=@($active | ForEach-Object {[PSCustomObject]@{pid=$_.live.pid;action=$_.live.action;step=$_.live.step;folder=$_.folder}})
$result['other_failed_operators']=@($snapshot.operators | Where-Object {$_.folder -ne $selected.folder -and $_.report.status -eq 'FAIL'} | Select-Object -First 3 | ForEach-Object {[PSCustomObject]@{folder=$_.folder;error=$_.report.error}})
if(@($snapshot.warnings).Count){$result['state_warnings']=$snapshot.warnings}
if($features.Count){$result['last_feature_saved_local']=($features | Sort-Object LastWriteTime -Descending | Select-Object -First 1).LastWriteTime.ToString('o')}
$result | ConvertTo-Json -Depth 10
