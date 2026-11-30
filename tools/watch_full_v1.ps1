# Read-only owner monitor. It does not launch/restart extraction or change any power settings.
[CmdletBinding()]
param([ValidateRange(10,3600)][int]$IntervalSeconds=60,[switch]$Once)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
function Signal-Owner([string]$Message){
    Write-Host $Message -ForegroundColor Yellow
    try{[Console]::Beep(900,300);[Console]::Beep(1100,300)}catch{}
}
do{
    try{
        $s=& (Join-Path $PSScriptRoot 'status_full_v1.ps1') | ConvertFrom-Json
        $stage=if($s.live_state){$s.live_state.step}else{'no_live_state'}
        Write-Host ('{0}  saved={1}/{2}  remaining={3}  process={4}  active_jobs={5}  step={6}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'),$s.saved_feature_files,$s.expected_unique,$s.remaining,$s.operator_running,$s.active_operator_count,$stage)
        if($s.active_operator_count -gt 1){Write-Warning 'Multiple active operators detected. Do not start another job; inspect their listed PIDs.'}
        if($s.verification){
            if($s.verification.status -eq 'PASS'){
                $verified=@($s.verification.checks | Where-Object {$_.name -eq 'verify_package' -and $_.exit_code -eq 0}).Count -gt 0
                if($verified -and $s.data_freeze_exists){Signal-Owner ('COMPLETE: package verification PASS. Report folder: '+$s.operator_folder)}
                else{Signal-Owner ('OPERATOR PASS: '+$s.verification.action+'; full package completion not confirmed by this report. Folder: '+$s.operator_folder)}
                return
            }
            Signal-Owner ('FAILED: '+$s.verification.error+' | Report folder: '+$s.operator_folder)
            return
        }
        if(-not $s.operator_running){
            Signal-Owner ('STOPPED OR INTERRUPTED: no validated active operator and no final report. Inspect '+$s.operator_folder)
            return
        }
        if($stage -eq 'extract_full' -and $s.last_feature_saved_local){
            $age=((Get-Date)-[datetime]$s.last_feature_saved_local).TotalMinutes
            if($age -gt 15){Write-Host ('ATTENTION: no new feature for '+[Math]::Round($age,1)+' minutes. Inspect logs/process; this alone does not prove failure.') -ForegroundColor Yellow}
        }
    }
    catch{Write-Warning ('Status temporarily unreadable: '+$_.Exception.Message+'. Retry; do not start a duplicate job.')}
    if($Once){return}
    Start-Sleep -Seconds $IntervalSeconds
}while($true)
