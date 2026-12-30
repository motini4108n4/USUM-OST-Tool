param([Parameter(Mandatory=$true)][string]$Destination)
$ErrorActionPreference = 'Stop'
if (Test-Path -LiteralPath $Destination) { throw 'Destination must be a new directory' }
$lock = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'SOURCE_LOCK.json') -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Path $Destination | Out-Null
foreach ($asset in $lock.assets) {
    if ([IO.Path]::GetFileName($asset.file) -ne $asset.file) { throw 'Invalid asset name' }
    $target = Join-Path $Destination $asset.file
    Invoke-WebRequest -Uri $asset.url -OutFile $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $asset.sha256) {
        throw "SHA-256 mismatch: $($asset.file)"
    }
}
Write-Host 'All release assets verified.'
