param([string]$GccExe='C:\msys64\ucrt64\bin\gcc.exe')
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
$gcc=(Resolve-Path -LiteralPath $GccExe).Path
$env:Path=(Split-Path -Parent $gcc)+';'+$env:Path
& $gcc -std=c11 -O3 -fno-fast-math -Wall -Wextra -Werror -shared pmd_audio_core.c -o pmd_audio_core.dll
if ($LASTEXITCODE -ne 0) {throw "gcc failed"}
& $gcc --version
Get-FileHash -Algorithm SHA256 .\pmd_audio_core.dll
