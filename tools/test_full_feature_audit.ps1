# Fault-injection checks on copied derived fixtures only. Original features are read-only.
[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
. (Join-Path $PSScriptRoot 'p01_native.ps1')
$node=(Get-Command node -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$audit=Get-ChildItem (Join-Path $root 'work/full_v1/recovery') -Directory |
    Where-Object {$_.Name -match '^audit_[0-9]{8}T[0-9]+$' -and (Test-Path -LiteralPath (Join-Path $_.FullName 'audit.mjs'))} |
    Sort-Object Name -Descending | Select-Object -First 1
if(-not $audit){throw 'Run audit_full_v1_features.ps1 first'}
$sample=Get-ChildItem (Join-Path $root 'versions/full_v1/features/by_sha') -File |
    Where-Object {$_.Name -match '^[a-f0-9]{64}\.npz$'} | Sort-Object Name | Select-Object -First 1
$sourceHash=(Get-FileHash -LiteralPath $sample.FullName -Algorithm SHA256).Hash
$stamp=Get-Date -Format 'yyyyMMddTHHmmssfff'
$out=Join-Path $root ('work/full_v1/recovery/audit_tests_'+$stamp)
$fixture=Join-Path $out 'fixture'
$features=Join-Path $fixture 'versions/full_v1/features/by_sha'
$steps=Join-Path $fixture 'versions/full_v1/state/steps'
New-Item -ItemType Directory -Path $features,$steps -Force | Out-Null
foreach($rel in @('features/extract.py','features/normalize.py','full/features.py','full/extract_worker.py')){
    $dest=Join-Path $fixture ('src/bdsl/'+$rel)
    New-Item -ItemType Directory -Path (Split-Path -Parent $dest) -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $root ('src/bdsl/'+$rel)) -Destination $dest
}
$stage=Get-Content -Raw -LiteralPath (Join-Path $root 'versions/full_v1/state/steps/P04_extract.json') | ConvertFrom-Json
$stage.expected_unique=1
$stage | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $steps 'P04_extract.json') -Encoding UTF8
$target=Join-Path $features $sample.Name
Copy-Item -LiteralPath $sample.FullName -Destination $target
$checks=[Collections.Generic.List[object]]::new()
function Invoke-AuditCase([string]$Name,[int]$ExpectedExit,[string]$ExpectedMessage=''){
    $report=Join-Path $out ($Name+'.json')
    $r=Invoke-P01Native -FilePath $node -ArgumentList @((Join-Path $audit.FullName 'audit.mjs'),$fixture,$report) -LogPath (Join-Path $out ($Name+'.log'))
    if($r.ExitCode -ne $ExpectedExit){throw ($Name+': unexpected exit '+$r.ExitCode)}
    $data=Get-Content -Raw -LiteralPath $report | ConvertFrom-Json
    if($ExpectedExit -eq 0 -and ($data.valid_files -ne 1 -or $data.errors.Count)){throw ($Name+': valid fixture rejected')}
    if($ExpectedExit -ne 0 -and -not (($data.errors | ConvertTo-Json -Depth 4) -match $ExpectedMessage)){throw ($Name+': wrong failure reason')}
    $checks.Add(@{name=$Name;status='PASS';exit_code=$r.ExitCode})
}
Invoke-AuditCase 'valid_derived_fixture' 0
$bytes=[IO.File]::ReadAllBytes($target)
[IO.File]::WriteAllBytes($target,$bytes[0..($bytes.Length-20)])
Invoke-AuditCase 'truncated_archive_rejected' 2 'ZIP end record'
Copy-Item -LiteralPath $sample.FullName -Destination $target -Force
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip=[IO.Compression.ZipFile]::Open($target,[IO.Compression.ZipArchiveMode]::Update)
try{
    $entry=$zip.GetEntry('x.npy')
    $stream=$entry.Open();$memory=[IO.MemoryStream]::new()
    try{$stream.CopyTo($memory);$array=$memory.ToArray()}finally{$stream.Dispose();$memory.Dispose()}
    if($array[6] -eq 1){$offset=10+[BitConverter]::ToUInt16($array,8)}else{$offset=12+[BitConverter]::ToUInt32($array,8)}
    [BitConverter]::GetBytes([single]::NaN).CopyTo($array,[int]$offset)
    $entry.Delete()
    $new=$zip.CreateEntry('x.npy');$stream=$new.Open()
    try{$stream.Write($array,0,$array.Length)}finally{$stream.Dispose()}
}finally{$zip.Dispose()}
Invoke-AuditCase 'nonfinite_points_rejected' 2 'Nonfinite points'
Copy-Item -LiteralPath $sample.FullName -Destination $target -Force
$bytes=[IO.File]::ReadAllBytes($target)
$end=$bytes.Length-22
if([BitConverter]::ToUInt32($bytes,$end) -ne 0x06054b50){throw 'Fixture ZIP end record changed'}
$central=[BitConverter]::ToUInt32($bytes,$end+16)
$crc=[BitConverter]::ToUInt32($bytes,[int]$central+16)
[BitConverter]::GetBytes([uint32]($crc -bxor 1)).CopyTo($bytes,[int]$central+16)
[IO.File]::WriteAllBytes($target,$bytes)
Invoke-AuditCase 'zip_crc_mismatch_rejected' 2 'ZIP CRC mismatch'
if((Get-FileHash -LiteralPath $sample.FullName -Algorithm SHA256).Hash -ne $sourceHash){throw 'Original feature changed'}
$checks.Add(@{name='original_feature_unchanged';status='PASS';sha256=$sourceHash.ToLowerInvariant()})
$result=@{status='PASS';checks=@($checks.ToArray());scope='Derived fixture integrity only; no research metrics';at=[DateTime]::UtcNow.ToString('o')}
$result | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath (Join-Path $out 'checks.json') -Encoding UTF8
$result | ConvertTo-Json -Depth 7
