# A source/notebook handoff bundle, explicitly NOT the completed feature-upload package.
[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$stamp=Get-Date -Format 'yyyyMMddTHHmmssfff'
$base=Join-Path $root 'work/export/full_v1'
$stage=Join-Path $base ('code_notebooks_'+$stamp)
New-Item -ItemType Directory -Path $stage -Force | Out-Null
$trees=@('src/bdsl','configs','tests','tools','web/avatar_viewer','versions/k400/src','versions/k400/tools','versions/full_v1/notebooks')
$files=[Collections.Generic.List[string]]::new()
foreach($tree in $trees){
    Get-ChildItem -LiteralPath (Join-Path $root $tree) -Recurse -File | Where-Object {
        $_.Extension -in @('.py','.ps1','.yaml','.yml','.js','.html','.ipynb') -and $_.FullName -notmatch '[\\/]__pycache__[\\/]'
    } | ForEach-Object { $files.Add($_.FullName) }
}
foreach($rel in @('pyproject.toml','uv.lock','.gitattributes','.gitignore','versions/full_v1/README_KAGGLE.md','versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md','agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md','agent_docs/P00_P16_REMAINING_WORK_STATUS.md','agent_docs/OVERNIGHT_RECOVERY_2026-11-29.md','agent_docs/FULL_V1_OWNER_RUNBOOK_2026-11-29.md','agent_docs/FULL_V1_OWNER_RUNBOOK_2026-11-29.docx','agent_docs/OPERATOR_MONITOR_CORRECTION_2026-11-29.md')){
    $p=Join-Path $root $rel
    if(Test-Path -LiteralPath $p){$files.Add($p)}
}
foreach($source in $files){
    $rel=[IO.Path]::GetRelativePath($root,$source)
    $destination=Join-Path $stage $rel
    New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $destination
}
$notice=@'
FULL_V1 SOURCE AND NOTEBOOK HANDOFF
Status: OWNER_RESUME_RUNNING_FULL_EXTRACTION_NOT_COMPLETE
Latest correction: PID 11216 from 08:37 is still extracting. The newer 08:41 PID 5072 failed with
a file sharing error. Do not launch another copy. The updated monitor discovers older live jobs;
duplicate operator guards and an exclusive OS handle prevent future concurrent operator launches.
Read agent_docs/OPERATOR_MONITOR_CORRECTION_2026-11-29.md before using the older dated snapshot.
This bundle contains code, tests, configs, the common viewer, ten operational notebooks and guide.
It does not contain a completed feature dataset, trained weights or new research results.
Python launch was denied on the assistant connection. Use the owner's existing Python environment.
For this interrupted dataset use the resume command below; it verifies, resumes and packages.
Latest owner run: 310 tests passed; 1,103 saved features passed independent audit before an unclean
reboot interrupted extraction. Resume in the normal owner terminal with tools/start_full_v1_background.ps1.
The owner launched the resume job at 08:41 local on 29 November 2026. At 08:54, 1,197 features were
saved and extraction was running. Monitor status_full_v1.ps1 or watch_full_v1.ps1; do not start a duplicate.
Read agent_docs/FULL_V1_OWNER_RUNBOOK_2026-11-29.docx for the full independent operating guide.
Do not upload this handoff as if it were the completed feature package.
Start with versions/full_v1/README_KAGGLE.md and agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md.
No install, download, upload, commit, push or final-test evaluation was performed.
'@
[IO.File]::WriteAllText((Join-Path $stage 'START_HERE.txt'),$notice,[Text.UTF8Encoding]::new($false))
$manifest=@(Get-ChildItem -LiteralPath $stage -Recurse -File | ForEach-Object {
    [PSCustomObject]@{path=[IO.Path]::GetRelativePath($stage,$_.FullName).Replace([IO.Path]::DirectorySeparatorChar,[char]'/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$manifest | Export-Csv -LiteralPath (Join-Path $stage 'BUNDLE_MANIFEST.csv') -NoTypeInformation -Encoding utf8
$zip=Join-Path $base ('BDSL_FULL_V1_CODE_NOTEBOOKS_'+$stamp+'.zip')
Add-Type -AssemblyName System.IO.Compression.FileSystem
[IO.Compression.ZipFile]::CreateFromDirectory($stage,$zip)
$archive=[IO.Compression.ZipFile]::OpenRead($zip)
try{
    foreach($row in $manifest){
        $entry=$archive.GetEntry($row.path)
        if(-not $entry){throw ('Missing archive entry: '+$row.path)}
        $stream=$entry.Open()
        try{$algorithm=[Security.Cryptography.SHA256]::Create();$got=[BitConverter]::ToString($algorithm.ComputeHash($stream)).Replace('-','').ToLowerInvariant()}
        finally{$stream.Dispose();if($algorithm){$algorithm.Dispose()}}
        if($got -ne $row.sha256 -or $entry.Length -ne $row.bytes){throw ('Archive payload mismatch: '+$row.path)}
    }
}finally{$archive.Dispose()}
$report=@{status='ARCHIVE_PAYLOAD_HASHES_PASS';files=$manifest.Count;zip=$zip;bytes=(Get-Item -LiteralPath $zip).Length;
    sha256=(Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant();runtime='NOT_RUN';feature_package='NOT_CREATED'}
$report | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $base 'LATEST_CODE_BUNDLE.json') -Encoding utf8
$report | ConvertTo-Json -Depth 5
