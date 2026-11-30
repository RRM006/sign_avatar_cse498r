# Build a private P01 source review snapshot using the available PowerShell runtime.
# No dataset payload, installation, upload, git staging or trained model is included.
[CmdletBinding()]
param()
$ErrorActionPreference = "Stop"
$projectRoot = Split-Path -Parent $PSScriptRoot
$outRoot = Join-Path $projectRoot "work/full_v1/foundation"
New-Item -ItemType Directory -Path $outRoot -Force | Out-Null
$zipPath = Join-Path $outRoot "P01_SOURCE_2026-11-28.zip"
$receiptPath = [IO.Path]::ChangeExtension($zipPath, ".json")
if ((Test-Path -LiteralPath $zipPath) -or (Test-Path -LiteralPath $receiptPath)) {
    throw "Refusing to overwrite an existing source snapshot/receipt."
}
Add-Type -AssemblyName System.IO.Compression
$utf8 = New-Object System.Text.UTF8Encoding($false, $true)
function Hash-Bytes([byte[]]$Bytes) {
    $h = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($h.ComputeHash($Bytes))).Replace("-","").ToLowerInvariant() }
    finally { $h.Dispose() }
}
function Canonical-Bytes([byte[]]$Bytes) {
    $text = $utf8.GetString($Bytes)
    if ($text.Length -and $text[0] -eq [char]0xFEFF) { $text = $text.Substring(1) }
    return $utf8.GetBytes($text.Replace("`r`n","`n").Replace("`r","`n"))
}
$trees = @{
    "src/bdsl"=@(".py"); "tests"=@(".py"); "configs"=@(".yaml",".yml")
    "tools"=@(".py",".ps1"); "versions/k400/src"=@(".py"); "versions/k400/tools"=@(".py",".ps1")
}
$source = @{}
foreach ($rel in @(".gitattributes",".gitignore","pyproject.toml","uv.lock")) {
    $p = Join-Path $projectRoot $rel
    if (Test-Path -LiteralPath $p) { $source[$rel] = [IO.File]::ReadAllBytes($p) }
}
foreach ($tree in $trees.Keys) {
    $dir = Join-Path $projectRoot $tree
    if (-not (Test-Path -LiteralPath $dir)) { continue }
    foreach ($f in Get-ChildItem -LiteralPath $dir -Recurse -File) {
        if ($trees[$tree] -notcontains $f.Extension) { continue }
        $rel = $f.FullName.Substring($projectRoot.Length + 1).Replace("\","/")
        if ($rel.Split("/") | Where-Object { $_.StartsWith(".") -or $_ -eq "__pycache__" }) { continue }
        $ancestor = $f
        while ($ancestor -and $ancestor.FullName -ne $projectRoot) {
            if ($ancestor.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw ("Linked source path: " + $rel) }
            $ancestor = $ancestor.Parent
            if (-not $ancestor -and $f -is [IO.FileInfo]) { $ancestor = $f.Directory; $f = $f.Directory }
        }
        $source[$rel] = [IO.File]::ReadAllBytes((Join-Path $projectRoot $rel))
    }
}
[string[]]$names = @($source.Keys)
[Array]::Sort($names, [StringComparer]::Ordinal)
$files = @{}
$contentLines = New-Object Text.StringBuilder
foreach ($name in $names) {
    [byte[]]$b = $source[$name]
    $canonical = Canonical-Bytes $b
    $contentHash = Hash-Bytes $canonical
    $files[$name] = @{ bytes=$b.Length; transport_sha256=(Hash-Bytes $b); content_sha256=$contentHash }
    [void]$contentLines.Append($name).Append([char]0).Append($contentHash).Append("`n")
}
Push-Location -LiteralPath $projectRoot
try {
    $commit = (& git rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw "git revision query failed" }
    $branch = (& git rev-parse --abbrev-ref HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw "git branch query failed" }
    $changed = @(& git status --porcelain)
    if ($LASTEXITCODE -ne 0) { throw "git status query failed" }
} finally { Pop-Location }
$code = @{ source="git"; commit=$commit; branch=$branch; dirty=[bool]$changed.Count; dirty_files=@($changed | Select-Object -First 50) }
$manifest = @{
    schema="bdsl-code-snapshot-v1"; created_utc=[DateTime]::UtcNow.ToString("o")
    code=$code; files=$files; content_sha256=(Hash-Bytes ($utf8.GetBytes($contentLines.ToString())))
    content_method="sorted-relative-path-NUL-canonical-text-sha256-LF-v1"
    scope="allowlisted working source bytes; no dataset, run, model or notebook output"
    builder="PowerShell/.NET fallback; new Python builder and verifier NOT_RUN"
}
$source["CODE_SNAPSHOT.json"] = $utf8.GetBytes(($manifest | ConvertTo-Json -Depth 10))
$stream = [IO.File]::Open($zipPath, [IO.FileMode]::CreateNew)
try {
    $archive = New-Object IO.Compression.ZipArchive($stream,[IO.Compression.ZipArchiveMode]::Create,$true)
    try {
        [string[]]$entryNames = @($source.Keys)
        [Array]::Sort($entryNames, [StringComparer]::Ordinal)
        foreach ($name in $entryNames) {
            $entry = $archive.CreateEntry($name,[IO.Compression.CompressionLevel]::Optimal)
            $entry.LastWriteTime = [DateTimeOffset]::new(1980,1,1,0,0,0,[TimeSpan]::Zero)
            $entryStream = $entry.Open()
            try { [byte[]]$b=$source[$name]; $entryStream.Write($b,0,$b.Length) }
            finally { $entryStream.Dispose() }
        }
    } finally { $archive.Dispose() }
} finally { $stream.Dispose() }
$verifyStream = [IO.File]::OpenRead($zipPath)
try {
    $archive = New-Object IO.Compression.ZipArchive($verifyStream,[IO.Compression.ZipArchiveMode]::Read,$true)
    try {
        if ($archive.Entries.Count -ne ($files.Count + 1)) { throw "Unexpected archive entry count" }
        foreach ($entry in $archive.Entries) {
            if (-not $source.ContainsKey($entry.FullName)) { throw "Unlisted archive entry" }
            $memory = New-Object IO.MemoryStream
            $inputStream = $entry.Open()
            try { $inputStream.CopyTo($memory); $b=$memory.ToArray() }
            finally { $inputStream.Dispose(); $memory.Dispose() }
            if ((Hash-Bytes $b) -ne (Hash-Bytes $source[$entry.FullName])) { throw ("Archive hash mismatch: " + $entry.FullName) }
        }
    } finally { $archive.Dispose() }
} finally { $verifyStream.Dispose() }
$receipt = @{
    schema=$manifest.schema; snapshot=[IO.Path]::GetFileName($zipPath); file_count=$files.Count
    snapshot_sha256=(Get-FileHash -LiteralPath $zipPath -Algorithm SHA256).Hash.ToLowerInvariant()
    code_content_sha256=$manifest.content_sha256; code=$code
    builder="PowerShell/.NET; Python runtime unavailable"
    verification="Every archived payload matches exact current-source bytes; Python tests NOT_RUN."
    builder_sha256=(Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash.ToLowerInvariant()
}
$utf8.GetBytes(($receipt | ConvertTo-Json -Depth 10)) | Set-Content -LiteralPath $receiptPath -Encoding Byte
$checks = @{
    schema="bdsl-p01-static-verification-v1"; created_utc=[DateTime]::UtcNow.ToString("o")
    source_snapshot="PASS"; snapshot_sha256=$receipt.snapshot_sha256; source_files=$files.Count
    test_function_definitions=@(Select-String -LiteralPath (Join-Path $projectRoot "tests/test_full_foundations.py") -Pattern "^def test_").Count
    pytest="NOT_RUN: interpreter launch failed"; python_imports="NOT_RUN"
    evidence="Filesystem and archive checks only, not Python or research validation."
}
$checks | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $outRoot "static_verification.json") -Encoding UTF8
$receipt | ConvertTo-Json -Depth 6
