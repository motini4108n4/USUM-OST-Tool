param(
    [Parameter(Mandatory = $true)][string]$FfmpegExe,
    [Parameter(Mandatory = $true)][string]$FfmpegLicense,
    [string]$PythonExe = '',
    [string]$DistDirectory = '',
    [string]$NativeCoreDll = '',
    [string]$GccExe = 'C:\msys64\ucrt64\bin\gcc.exe'
)
$ErrorActionPreference = 'Stop'
$projectRoot = $PSScriptRoot
$specPath = Join-Path $PSScriptRoot 'build\USUM_OST_Tool.spec'
$ffmpegExePath = (Resolve-Path -LiteralPath $FfmpegExe).Path
$ffmpegLicensePath = (Resolve-Path -LiteralPath $FfmpegLicense).Path
if ($PythonExe) {
    $pythonPath = (Resolve-Path -LiteralPath $PythonExe).Path
} else {
    $pythonPath = (Get-Command python -ErrorAction Stop).Source
}
$pythonVersion = & $pythonPath -c 'import platform; print(platform.python_version())'
$pyinstallerVersion = & $pythonPath -c 'import PyInstaller; print(PyInstaller.__version__)'
if ($pythonVersion.Trim() -ne '3.15.0') {
    throw "Python 3.15.0 is required for this reviewed build. Found $pythonVersion"
}
if ($pyinstallerVersion.Trim() -ne '6.22.3') {
    throw "PyInstaller 6.22.3 is required for this reviewed build. Found $pyinstallerVersion"
}
if ($NativeCoreDll) {
    $nativePath = (Resolve-Path -LiteralPath $NativeCoreDll).Path
} else {
    $nativeDir = Join-Path $PSScriptRoot 'native'
    & (Join-Path $nativeDir 'build_native.ps1') -GccExe $GccExe
    $nativePath = (Resolve-Path -LiteralPath (Join-Path $nativeDir 'pmd_audio_core.dll')).Path
}
$env:USUM_NATIVE_DLL = $nativePath
$env:USUM_FFMPEG_EXE = $ffmpegExePath
$env:USUM_FFMPEG_LICENSE = $ffmpegLicensePath
# Stabilize PyInstaller's base-library ordering and PE timestamp for this release.
$env:PYTHONHASHSEED = '0'
$env:SOURCE_DATE_EPOCH = '1798329600'
$distPath = if ($DistDirectory) { $DistDirectory } else { Join-Path $projectRoot 'release_candidate' }
$workPath = Join-Path $projectRoot 'build_work'
& $pythonPath -m PyInstaller --noconfirm --clean --distpath $distPath --workpath $workPath $specPath
if ($LASTEXITCODE -ne 0) {
    throw "PyInstaller exited with code $LASTEXITCODE"
}
Write-Output "Built to $distPath\USUM OST Tool"
