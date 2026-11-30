# Capture a native application's text without treating stderr as a failed process.
# Return the actual exit code; launching/logging failures still throw.
function Invoke-P01Native {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory=$true)][string]$FilePath,
        [string[]]$ArgumentList = @(),
        [Parameter(Mandatory=$true)][string]$LogPath
    )
    $application = Get-Command -Name $FilePath -CommandType Application -ErrorAction Stop | Select-Object -First 1
    $savedPreference = $ErrorActionPreference
    $exitCode = $null
    try {
        # Windows PowerShell converts native stderr to ErrorRecord objects. Stop would turn a
        # harmless Git warning into a terminating error before LASTEXITCODE could be checked.
        $ErrorActionPreference = "Continue"
        $global:LASTEXITCODE = $null
        $nativeOutput = @(& $application.Source @ArgumentList 2>&1)
        $exitCode = $global:LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $savedPreference
    }
    $lines = @($nativeOutput | ForEach-Object { $_.ToString() })
    $lines | Set-Content -LiteralPath $LogPath -Encoding UTF8 -ErrorAction Stop
    if ($null -eq $exitCode) {
        throw "Native application did not return an exit code: $FilePath (see $LogPath)"
    }
    return [PSCustomObject]@{ ExitCode=[int]$exitCode; Output=$lines; LogPath=$LogPath }
}
