# Shared read-only operator discovery. The newest log folder need not be the live job.
function Get-FullV1OperatorSnapshot {
    [CmdletBinding()]
    param([Parameter(Mandatory=$true)][string]$Root)
    $base=Join-Path $Root 'work/full_v1/operator'
    $operators=@();$warnings=@()
    if(Test-Path -LiteralPath $base){
        foreach($folder in @(Get-ChildItem -LiteralPath $base -Directory | Sort-Object Name -Descending)){
            $livePath=Join-Path $folder.FullName 'live_status.json'
            $reportPath=Join-Path $folder.FullName 'verification.json'
            $live=$null;$report=$null;$alive=$false;$identity=$false
            try{if(Test-Path -LiteralPath $livePath){$live=Get-Content -Raw -LiteralPath $livePath | ConvertFrom-Json}}catch{$warnings+=('Unreadable state: '+$livePath)}
            try{if(Test-Path -LiteralPath $reportPath){$report=Get-Content -Raw -LiteralPath $reportPath | ConvertFrom-Json}}catch{$warnings+=('Unreadable report: '+$reportPath)}
            if($live -and $live.pid){
                $process=Get-Process -Id $live.pid -ErrorAction SilentlyContinue
                if($process){
                    try{
                        if($live.process_started_utc){
                            $expected=([datetime]$live.process_started_utc).ToUniversalTime()
                        }else{
                            # Older operator states have no process birth time. Their folder was
                            # created immediately after process startup, before the first command.
                            $expected=[datetime]::ParseExact($folder.Name,'yyyyMMddTHHmmssfff',[Globalization.CultureInfo]::InvariantCulture)
                            $expected=[datetime]::SpecifyKind($expected,[DateTimeKind]::Local).ToUniversalTime()
                        }
                        $identity=[Math]::Abs(($process.StartTime.ToUniversalTime()-$expected).TotalSeconds) -lt 10
                        $alive=$identity -and -not $process.HasExited
                    }catch{$warnings+=('Cannot validate process identity: '+$folder.FullName)}
                }
            }
            $active=$alive -and -not $report -and $live.state -in @('STARTING','RUNNING','STEP_COMPLETE')
            $lastUpdate=$folder.LastWriteTimeUtc
            if($report){
                $lastUpdate=if($report.created_utc){([datetime]$report.created_utc).ToUniversalTime()}else{(Get-Item -LiteralPath $reportPath).LastWriteTimeUtc}
            }elseif($live.at){$lastUpdate=([datetime]$live.at).ToUniversalTime()}
            $operators += [PSCustomObject]@{folder=$folder.FullName;name=$folder.Name;live=$live;report=$report;
                process_alive=$alive;identity_matches=$identity;active=$active;last_update_utc=$lastUpdate}
        }
    }
    $active=@($operators | Where-Object {$_.active})
    $selected=if($active.Count){$active[0]}elseif($operators.Count){$operators | Sort-Object last_update_utc -Descending | Select-Object -First 1}else{$null}
    [PSCustomObject]@{operators=$operators;active=$active;selected=$selected;warnings=$warnings}
}

function Assert-FullV1OperatorIdle {
    [CmdletBinding()]
    param([Parameter(Mandatory=$true)][string]$Root)
    $snapshot=Get-FullV1OperatorSnapshot -Root $Root
    if(@($snapshot.active).Count){
        $jobs=@($snapshot.active | ForEach-Object {'PID '+$_.live.pid+' at '+$_.folder})
        throw ('A full_v1 operator is already running: '+($jobs -join '; ')+'. Monitor it; do not start a duplicate.')
    }
    if(@($snapshot.warnings).Count){throw ('Cannot safely determine operator state: '+($snapshot.warnings -join '; '))}
}
