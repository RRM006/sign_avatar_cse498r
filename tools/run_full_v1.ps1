# Owner-PC operator. No install/download/upload, Git mutation, training or final-test execution.
[CmdletBinding()]
param(
    [ValidateSet('Verify','Prepare','Package','PrepareAndPackage','ResumeAndPackage')][string]$Action = 'Verify',
    [string]$PythonPath = '',
    [string]$PackageOut = '',
    [switch]$KeepAwake
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
if (-not $PythonPath) { $PythonPath = Join-Path $root '.venv/Scripts/python.exe' }
. (Join-Path $PSScriptRoot 'p01_native.ps1')
. (Join-Path $PSScriptRoot 'full_v1_operator_state.ps1')
Assert-FullV1OperatorIdle -Root $root
# Hold one OS-owned lock for the whole operator. A crashed process releases the handle;
# the leftover empty lock file is harmless and must not be deleted to bypass a live job.
$lockDirectory=Join-Path $root 'work/full_v1/recovery'
New-Item -ItemType Directory -Path $lockDirectory -Force | Out-Null
try{$operatorLock=[IO.File]::Open((Join-Path $lockDirectory 'operator.lock'),[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)}
catch{throw 'Another full_v1 operator holds the execution lock. Inspect status; do not start a duplicate.'}
$operatorBirth=(Get-Process -Id $PID).StartTime.ToUniversalTime().ToString('o')
try {
$stamp = Get-Date -Format 'yyyyMMddTHHmmssfff'
$logs = Join-Path $root ('work/full_v1/operator/' + $stamp)
New-Item -ItemType Directory -Path $logs -Force | Out-Null
$checks = [Collections.Generic.List[object]]::new()
$protected = @('dataset/initial_dataset/FinalSheet2.xlsx','work/paired_dataset/FinalSheet2_paired.xlsx',
               'versions/k400/data/SPLIT_LOCK.json','versions/k400/outputs/FINAL_TEST_LOCK.json')
$before = @{}
foreach ($rel in $protected) { $before[$rel] = (Get-FileHash -LiteralPath (Join-Path $root $rel) -Algorithm SHA256).Hash }
$oldPath = $env:PYTHONPATH
$oldBytecode = $env:PYTHONDONTWRITEBYTECODE
$failure = $null
$counter = 0
$awake=$false
function Write-OperatorState([string]$State,[string]$Step,[object]$ExitCode=$null) {
    $record=@{schema='bdsl-full-live-state-v1';at=[DateTime]::UtcNow.ToString('o');pid=$PID;
        process_started_utc=$operatorBirth;action=$Action;state=$State;step=$Step;exit_code=$ExitCode;log_root=$logs}
    $record | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $logs 'live_status.json') -Encoding UTF8
}
function Invoke-Checked([string]$Name,[string[]]$CommandArgs) {
    $script:counter++
    $log = Join-Path $logs ('{0:D2}_{1}.log' -f $script:counter,$Name)
    Write-OperatorState 'RUNNING' $Name
    ('Started '+[DateTime]::UtcNow.ToString('o')+': '+$Name) | Set-Content -LiteralPath $log -Encoding UTF8
    Write-Output ('Starting '+$Name+'; status: '+(Join-Path $logs 'live_status.json'))
    $result = Invoke-P01Native -FilePath $PythonPath -ArgumentList $CommandArgs -LogPath $log
    $checks.Add(@{name=$Name;command=(@($PythonPath)+$CommandArgs);exit_code=$result.ExitCode;log=$log})
    Write-OperatorState $(if($result.ExitCode -eq 0){'STEP_COMPLETE'}else{'FAILED'}) $Name $result.ExitCode
    $result.Output | ForEach-Object { Write-Output $_ }
    if ($result.ExitCode -ne 0) { throw "$Name failed; see $log" }
}
try {
    Push-Location -LiteralPath $root
    $env:PYTHONPATH = @((Join-Path $root 'src'),(Join-Path $root 'versions/k400/src'),(Join-Path $root 'tests'),$oldPath) -join [IO.Path]::PathSeparator
    $env:PYTHONDONTWRITEBYTECODE = '1'
    if($KeepAwake){
        if(-not ('BDSLFullPower' -as [type])){
            Add-Type -TypeDefinition 'using System.Runtime.InteropServices; public static class BDSLFullPower { [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags); }'
        }
        if([BDSLFullPower]::SetThreadExecutionState([uint32]2147483649) -eq 0){throw 'Temporary idle-sleep prevention request failed'}
        $awake=$true
    }
    Invoke-Checked 'python_launch' @('-c','import sys; print(sys.version); print(sys.executable)')
    Invoke-Checked 'pytest' @('-m','pytest','-q','--basetemp',(Join-Path $logs 'pytest_tmp'))
    Invoke-Checked 'cli_help' @('-m','bdsl.full','--help')
    Invoke-Checked 'notebook_schema_and_code' @('tools/verify_full_notebooks.py')
    if ($Action -in @('Prepare','PrepareAndPackage','ResumeAndPackage')) {
        if($Action -eq 'ResumeAndPackage'){
            foreach($step in @('P02','P03_manifest','P03_split')){
                $stateFile=Join-Path $root ('versions/full_v1/state/steps/'+$step+'.json')
                if(-not(Test-Path -LiteralPath $stateFile)){throw ('Cannot resume: missing '+$step+' evidence')}
                $state=Get-Content -Raw -LiteralPath $stateFile | ConvertFrom-Json
                if($state.status -ne 'PASS'){throw ('Cannot resume: '+$step+' is not PASS')}
            }
            foreach($rel in @('data/paired_manifest.csv','data/manifest.csv','data/split_draft.csv')){
                if(-not(Test-Path -LiteralPath (Join-Path $root ('versions/full_v1/'+$rel)))){throw ('Cannot resume: missing '+$rel)}
            }
            # Preserve the interrupted session's real timing/failure evidence before the extractor
            # starts its next per-call log. Never touch the extraction implementation/version.
            $backup=Join-Path $logs 'before_resume'
            New-Item -ItemType Directory -Path $backup -Force | Out-Null
            foreach($name in @('extraction_timing.csv','extraction_failures.csv')){
                $old=Join-Path $root ('versions/full_v1/qc/'+$name)
                if(Test-Path -LiteralPath $old){Copy-Item -LiteralPath $old -Destination (Join-Path $backup $name)}
            }
            & (Join-Path $PSScriptRoot 'audit_full_v1_features.ps1')
            $checks.Add(@{name='saved_feature_audit';status='PASS';evidence='Independent NPZ schema/finite/mask/time/source checks'})
        }
        else{
            Invoke-Checked 'pairs' @('-m','bdsl.full','pairs')
            Invoke-Checked 'manifest' @('-m','bdsl.full','manifest','--resume')
            Invoke-Checked 'split_draft' @('-m','bdsl.full','split')
            Invoke-Checked 'extract_benchmark' @('-m','bdsl.full','extract','--benchmark')
        }
        Invoke-Checked 'extract_full' @('-m','bdsl.full','extract','--resume')
        Invoke-Checked 'qc' @('-m','bdsl.full','qc')
        Invoke-Checked 'finalize_data' @('-m','bdsl.full','split','--finalize-data')
        Invoke-Checked 'preprocess' @('-m','bdsl.full','preprocess')
    }
    if ($Action -in @('Package','PrepareAndPackage','ResumeAndPackage')) {
        if (-not $PackageOut) { $PackageOut = Join-Path $root ('work/export/full_v1/kaggle_package_' + $stamp) }
        Invoke-Checked 'package' @('-m','bdsl.full','package','--out',$PackageOut)
        Invoke-Checked 'verify_package' @('-m','bdsl.full','verify-package','--root',$PackageOut)
    }
}
catch { $failure = $_.Exception.Message }
finally {
    if($awake){[void][BDSLFullPower]::SetThreadExecutionState([uint32]2147483648)}
    Pop-Location
    $env:PYTHONPATH = $oldPath
    $env:PYTHONDONTWRITEBYTECODE = $oldBytecode
    foreach ($rel in $protected) {
        $after = (Get-FileHash -LiteralPath (Join-Path $root $rel) -Algorithm SHA256).Hash
        $checks.Add(@{name=('unchanged:'+$rel);pass=($after -eq $before[$rel]);sha256=$after})
        if ($after -ne $before[$rel]) { $failure = 'Protected input changed: ' + $rel }
    }
    $report = @{schema='bdsl-full-operator-v1';created_utc=[DateTime]::UtcNow.ToString('o');action=$Action;
        status=$(if ($failure) {'FAIL'} else {'PASS'});error=$failure;checks=@($checks.ToArray());
        training='NOT_RUN';final_test='NOT_ATTEMPTED';upload='NOT_PERFORMED'}
    $report | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $logs 'verification.json') -Encoding UTF8
    Write-OperatorState $(if($failure){'FAILED'}else{'COMPLETE'}) 'operator_finished'
    Write-Output ('Report: ' + (Join-Path $logs 'verification.json'))
}
if ($failure) { Write-Output $failure; exit 2 }
exit 0
}finally{if($operatorLock){$operatorLock.Dispose()}}
