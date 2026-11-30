# Owner-authorized reversible cleanup. Moves generated/superseded items only; never deletes.
[CmdletBinding()]
param([switch]$Apply)
$ErrorActionPreference='Stop'
$root=[IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot)).TrimEnd('\')
$work=[IO.Path]::GetFullPath((Join-Path $root 'work')).TrimEnd('\')
if(-not(Test-Path -LiteralPath $work -PathType Container)){throw 'Project work directory missing'}
if((Get-Item -LiteralPath $work).Attributes -band [IO.FileAttributes]::ReparsePoint){throw 'Work root is a reparse point'}
$state=& (Join-Path $PSScriptRoot 'status_full_v1.ps1') | ConvertFrom-Json
if($state.operator_running){throw 'An operator is active; do not move its work files'}
$stamp=Get-Date -Format 'yyyyMMddTHHmmssfff'
$junk=Join-Path $work ('junk/'+$stamp)
$records=Join-Path $work ('cleanup_records/'+$stamp)
$candidates=[Collections.Generic.List[object]]::new()
$skipped=[Collections.Generic.List[object]]::new()

function Assert-WorkPath([string]$Path){
    $full=[IO.Path]::GetFullPath($Path)
    if(-not $full.StartsWith($work+'\',[StringComparison]::OrdinalIgnoreCase)){throw ('Outside work root: '+$full)}
    $relative=[IO.Path]::GetRelativePath($work,$full)
    $cursor=$work
    foreach($part in $relative.Split([IO.Path]::DirectorySeparatorChar)){
        $cursor=Join-Path $cursor $part
        if(Test-Path -LiteralPath $cursor){
            if((Get-Item -LiteralPath $cursor -Force).Attributes -band [IO.FileAttributes]::ReparsePoint){throw ('Reparse point not moved: '+$cursor)}
        }
    }
    return $full
}

function Get-OrdinaryFiles([string]$Path){
    $item=Get-Item -LiteralPath $Path -Force
    if($item.Attributes -band [IO.FileAttributes]::ReparsePoint){throw ('Reparse point skipped: '+$Path)}
    if(-not $item.PSIsContainer){return @($item)}
    $result=@()
    foreach($child in @(Get-ChildItem -LiteralPath $Path -Force -ErrorAction Stop)){
        if($child.Attributes -band [IO.FileAttributes]::ReparsePoint){throw ('Nested reparse point skipped: '+$child.FullName)}
        if($child.PSIsContainer){$result+=@(Get-OrdinaryFiles $child.FullName)}else{$result+=$child}
    }
    return $result
}

function Add-Candidate([string]$Relative,[string]$Reason){
    $path=Join-Path $work $Relative
    if(-not(Test-Path -LiteralPath $path)){return}
    try{
        $path=Assert-WorkPath $path
        $files=@(Get-OrdinaryFiles $path)
        foreach($existing in $candidates){
            if($path -eq $existing.source -or $path.StartsWith($existing.source+'\',[StringComparison]::OrdinalIgnoreCase)){return}
            if($existing.source.StartsWith($path+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Overlapping cleanup candidates'}
        }
        $relative=[IO.Path]::GetRelativePath($work,$path)
        $candidates.Add([PSCustomObject]@{source=$path;relative=$relative;destination=(Join-Path $junk $relative);
            reason=$Reason;files=$files;file_count=$files.Count;bytes=[long](($files|Measure-Object Length -Sum).Sum)})
    }catch{$skipped.Add([PSCustomObject]@{path=$path;reason=$_.Exception.Message})}
}

Add-Type -AssemblyName System.IO.Compression.FileSystem
function Assert-ExpandedArchiveCopy([string]$Directory,[string]$Zip){
    if(-not(Test-Path -LiteralPath $Zip)){throw ('No preserved archive for staging directory: '+$Directory)}
    $files=@(Get-OrdinaryFiles $Directory)
    $archive=[IO.Compression.ZipFile]::OpenRead($Zip)
    try{
        $entries=@($archive.Entries | Where-Object {-not $_.FullName.EndsWith('/')})
        if($entries.Count -ne $files.Count){throw 'Expanded staging/archive file counts differ'}
        foreach($file in $files){
            $rel=[IO.Path]::GetRelativePath($Directory,$file.FullName).Replace('\','/')
            $entry=$archive.GetEntry($rel)
            if(-not $entry -or $entry.Length -ne $file.Length){throw ('Staging/archive mismatch: '+$rel)}
            $stream=$entry.Open();$algorithm=[Security.Cryptography.SHA256]::Create()
            try{$hash=[BitConverter]::ToString($algorithm.ComputeHash($stream)).Replace('-','')}finally{$stream.Dispose();$algorithm.Dispose()}
            if($hash -ne (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash){throw ('Staging/archive hash differs: '+$rel)}
        }
    }finally{$archive.Dispose()}
}

$export=Join-Path $work 'export/full_v1'
$latest=Get-Content -Raw -LiteralPath (Join-Path $export 'LATEST_CODE_BUNDLE.json') | ConvertFrom-Json
foreach($directory in @(Get-ChildItem -LiteralPath $export -Directory | Where-Object {$_.Name -like 'code_notebooks_*'})){
    $suffix=$directory.Name.Substring('code_notebooks_'.Length)
    $archive=Join-Path $export ('BDSL_FULL_V1_CODE_NOTEBOOKS_'+$suffix+'.zip')
    try{Assert-ExpandedArchiveCopy $directory.FullName $archive;Add-Candidate ('export/full_v1/'+$directory.Name) 'Expanded code staging copy verified identical to its archive'}
    catch{$skipped.Add([PSCustomObject]@{path=$directory.FullName;reason=$_.Exception.Message})}
}
foreach($file in @(Get-ChildItem -LiteralPath $export -File -Filter 'BDSL_FULL_V1_CODE_NOTEBOOKS_*.zip')){
    if($file.FullName -ne $latest.zip){Add-Candidate ('export/full_v1/'+$file.Name) 'Superseded code handoff archive; latest source archive and actual Kaggle package retained'}
}
$p16=Get-Content -Raw -LiteralPath (Join-Path $export 'LATEST_P16_HANDOFF.json') | ConvertFrom-Json
foreach($directory in @(Get-ChildItem -LiteralPath $export -Directory | Where-Object {$_.Name -like 'P16_GUIDE_NOTEBOOKS_*'})){
    try{Assert-ExpandedArchiveCopy $directory.FullName $p16.zip;Add-Candidate ('export/full_v1/'+$directory.Name) 'Expanded guide/notebook staging copy verified identical to retained ZIP'}
    catch{$skipped.Add([PSCustomObject]@{path=$directory.FullName;reason=$_.Exception.Message})}
}
$planning=Join-Path $work 'export/BDSL_PLANNING_REVIEW_2026-11-28'
if(Test-Path -LiteralPath $planning){
    try{Assert-ExpandedArchiveCopy $planning ($planning+'.zip');Add-Candidate 'export/BDSL_PLANNING_REVIEW_2026-11-28' 'Expanded planning handoff duplicates its retained archive'}
    catch{$skipped.Add([PSCustomObject]@{path=$planning;reason=$_.Exception.Message})}
}
Add-Candidate 'export/BDSL_P01_DELIVERY_2026-11-28.zip' 'Superseded first P01 delivery; v2 and foundation snapshot retained'
Add-Candidate 'export/BDSL_P01_DELIVERY_2026-11-28.receipt.json' 'Receipt for superseded first P01 delivery archived together'
foreach($name in @('report_build','report_revision','report_final3')){
    foreach($file in @(Get-ChildItem -LiteralPath (Join-Path $work ($name+'/qa')) -Recurse -File | Where-Object {$_.Extension -in @('.png','.jpg','.jpeg','.webp')})){
        Add-Candidate ([IO.Path]::GetRelativePath($work,$file.FullName)) 'Regenerable report QA image; check JSON and report sources/templates retained'
    }
}
Add-Candidate 'report_revision/v1_checkpoint' 'Superseded report ZIP checkpoint; current final report and LaTeX project retained'
Add-Candidate 'report_final3/checkpoint' 'Superseded 65-page report checkpoint; current final report and LaTeX project retained'
Add-Candidate 'report_build/probe.tex' 'Disposable compiler probe'
if(Test-Path -LiteralPath (Join-Path $work 'report_build/tectonic_cache')){
    if(-not @(Get-ChildItem -LiteralPath (Join-Path $work 'report_build/tectonic_cache') -Force).Count){Add-Candidate 'report_build/tectonic_cache' 'Empty temporary compiler cache'}
}
Add-Candidate 'full_v1/handoff_build_20261129/pdf_pages' 'Regenerable owner-guide page PNGs; delivered guide and QA result retained'
Add-Candidate 'full_v1/handoff_build_20261129/render' 'Empty failed document-render output directory'
foreach($directory in @(Get-ChildItem -LiteralPath (Join-Path $work 'full_v1/recovery') -Directory)){
    if($directory.Name -like 'audit_tests_*'){Add-Candidate ('full_v1/recovery/'+$directory.Name+'/fixture') 'Copied/corrupted engineering fixtures; real audit reports/checks retained'}
    if($directory.Name -like 'operator_tests_*'){Add-Candidate ('full_v1/recovery/'+$directory.Name+'/work') 'Synthetic operator-state fixture tree; checks.json retained'}
}
foreach($operator in @(Get-ChildItem -LiteralPath (Join-Path $work 'full_v1/operator') -Directory)){
    Add-Candidate ('full_v1/operator/'+$operator.Name+'/pytest_tmp') 'Pytest-generated temporary files only; actual operator reports/logs retained'
}
$pairedManifest=@(Import-Csv -LiteralPath (Join-Path $work 'paired_dataset/ARTIFACT_MANIFEST.csv'))
if($pairedManifest.File -notcontains 'FinalSheet2_paired.xlsx.inspect.ndjson'){
    Add-Candidate 'paired_dataset/FinalSheet2_paired.xlsx.inspect.ndjson' 'Verbose spreadsheet inspection cache; not a declared paired artifact or pipeline input'
}
if(Test-Path -LiteralPath (Join-Path $work 'uv_cache')){
    $cache=@(Get-OrdinaryFiles (Join-Path $work 'uv_cache'))
    if(-not @($cache | Where-Object {$_.Name -notin @('.gitignore','.lock','CACHEDIR.TAG','.git') -or $_.Length -gt 4096}).Count){
        Add-Candidate 'uv_cache' 'Empty/recreatable cache markers only; no dependency packages'
    }
}

$plan=@($candidates | Select-Object source,destination,reason,file_count,bytes)
$summary=[ordered]@{mode=$(if($Apply){'APPLY'}else{'DRY_RUN'});candidate_items=$plan.Count;
    files=[long](($plan|Measure-Object file_count -Sum).Sum);bytes=[long](($plan|Measure-Object bytes -Sum).Sum);
    junk=$junk;records=$records;skipped=@($skipped)}
if(-not $Apply){$summary|ConvertTo-Json -Depth 6;return}

# Before any move, resolve and check every absolute source and destination stays within work.
foreach($item in $candidates){
    [void](Assert-WorkPath $item.source);[void](Assert-WorkPath $item.destination)
    if(-not $item.destination.StartsWith($junk+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destination escaped the intended junk batch'}
    if(Test-Path -LiteralPath $item.destination){throw ('Refusing overwrite: '+$item.destination)}
}
New-Item -ItemType Directory -Path $junk,$records -Force|Out-Null
$plan|Export-Csv -LiteralPath (Join-Path $records 'CANDIDATES.csv') -NoTypeInformation -Encoding UTF8
$skipped|Export-Csv -LiteralPath (Join-Path $records 'SKIPPED.csv') -NoTypeInformation -Encoding UTF8
$protectedPaths=@('dataset/initial_dataset/FinalSheet2.xlsx','work/paired_dataset/FinalSheet2_paired.xlsx',
 'versions/k400/data/SPLIT_LOCK.json','versions/k400/outputs/FINAL_TEST_LOCK.json',
 'work/registry.csv','work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip',
 'work/export/full_v1/LATEST_CODE_BUNDLE.json','work/full_v1/operator/20261129T083704617/verification.json')
$protected=@($protectedPaths|ForEach-Object {$path=Join-Path $root $_;[PSCustomObject]@{path=$path;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash}})
$protected|Export-Csv -LiteralPath (Join-Path $records 'PROTECTED_BEFORE.csv') -NoTypeInformation -Encoding UTF8
$moves=@();$manifest=@()
foreach($item in $candidates){
    $hashes=@($item.files|ForEach-Object {[PSCustomObject]@{source=$_.FullName;destination=(Join-Path $junk ([IO.Path]::GetRelativePath($work,$_.FullName)));
        bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash}})
    try{
        [void](Assert-WorkPath $item.source);[void](Assert-WorkPath $item.destination)
        New-Item -ItemType Directory -Path (Split-Path -Parent $item.destination) -Force|Out-Null
        Move-Item -LiteralPath $item.source -Destination $item.destination -ErrorAction Stop
        foreach($file in $hashes){
            if(-not(Test-Path -LiteralPath $file.destination) -or (Get-FileHash -LiteralPath $file.destination -Algorithm SHA256).Hash -ne $file.sha256){throw ('Moved payload hash differs: '+$file.destination)}
        }
        if(Test-Path -LiteralPath $item.source){throw ('Source still exists after move: '+$item.source)}
        $manifest+=$hashes
        $moves+=[PSCustomObject]@{source=$item.source;destination=$item.destination;status='MOVED_HASH_PASS';files=$hashes.Count;bytes=$item.bytes;reason=$item.reason;error=''}
    }catch{
        $moves+=[PSCustomObject]@{source=$item.source;destination=$item.destination;status='FAILED';files=0;bytes=0;reason=$item.reason;error=$_.Exception.Message}
    }
    $moves|Export-Csv -LiteralPath (Join-Path $records 'MOVE_RESULTS.csv') -NoTypeInformation -Encoding UTF8
    $manifest|Export-Csv -LiteralPath (Join-Path $records 'MOVE_MANIFEST.csv') -NoTypeInformation -Encoding UTF8
}
foreach($file in $protected){if((Get-FileHash -LiteralPath $file.path -Algorithm SHA256).Hash -ne $file.sha256){throw ('Protected file changed: '+$file.path)}}
# Verify the actual immutable upload package still matches its entire declared payload manifest.
$package=Join-Path $work 'export/full_v1/kaggle_package_20261129T083704617'
$packageRows=@(Import-Csv -LiteralPath (Join-Path $package 'UPLOAD_MANIFEST.csv'))
foreach($row in $packageRows){
    $path=Join-Path $package $row.path
    if(-not(Test-Path -LiteralPath $path) -or (Get-Item -LiteralPath $path).Length -ne [long]$row.bytes -or (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $row.sha256){throw ('Kept Kaggle package mismatch: '+$row.path)}
}
$success=@($moves|Where-Object {$_.status -eq 'MOVED_HASH_PASS'})
$summary['moved_items']=$success.Count
$summary['moved_files']=[long](($success|Measure-Object files -Sum).Sum)
$summary['moved_bytes']=[long](($success|Measure-Object bytes -Sum).Sum)
$summary['failed_items']=@($moves|Where-Object {$_.status -eq 'FAILED'}).Count
$summary['kept_package_payload_hashes_pass']=$packageRows.Count
$summary['protected_hashes_pass']=$protected.Count
$summary['deleted_files']=0
$summary['status']=if($summary.failed_items){'PARTIAL_MOVE_FAILURES_RECORDED'}else{'PASS'}
$summary|ConvertTo-Json -Depth 7|Set-Content -LiteralPath (Join-Path $records 'RESULT.json') -Encoding UTF8
$summary|ConvertTo-Json -Depth 7
