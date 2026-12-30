# Public review build. Includes authorized creator title maps and credited fan icon; omits cover artwork.
# Supply the reviewed FFmpeg binary and its license text via environment.
import os

project_root = os.path.abspath(os.path.join(SPECPATH, os.pardir))
source_dir = os.path.join(project_root, "USUM_OST_Tool")
ffmpeg_exe = os.environ["USUM_FFMPEG_EXE"]
ffmpeg_license = os.environ["USUM_FFMPEG_LICENSE"]
ffmpeg_dir = os.path.dirname(ffmpeg_exe)
native_dll = os.environ["USUM_NATIVE_DLL"]
license_dir = os.path.join(project_root, "licenses")

a = Analysis(
    [os.path.join(source_dir, "app.py")],
    pathex=[source_dir],
    binaries=[
        (native_dll, "."),
        (os.path.join(ffmpeg_dir, "ffmpeg.exe"), os.path.join("ffmpeg", "bin")),
        (os.path.join(ffmpeg_dir, "ffprobe.exe"), os.path.join("ffmpeg", "bin")),
        (os.path.join(ffmpeg_dir, "libmp3lame-0.dll"), os.path.join("ffmpeg", "bin")),
    ],
    datas=[
        (ffmpeg_license, "ffmpeg"),
        (license_dir, "licenses"),
        (os.path.join(source_dir, "locales"), "locales"),
        (os.path.join(project_root, "language"), "language"),
        (os.path.join(source_dir, "artwork", "un.ico"), "artwork"),
    ],
    hiddenimports=[
        "PIL.Image", "PIL.ImageTk", "PIL._tkinter_finder", "mutagen",
        "mutagen.mp3", "mutagen.mp4", "mutagen.id3", "mutagen.flac",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
# PyInstaller also discovers the LAME DLL at the bundle root. FFmpeg loads the
# explicitly bundled copy beside ffmpeg.exe; keep that replaceable copy only.
a.binaries = [item for item in a.binaries
              if item[0].replace('\\', '/').lower() != 'libmp3lame-0.dll']
# Windows 10/11 system UCRT; Microsoft runtime installed by users from Microsoft.
a.binaries = [item for item in a.binaries if not (
    os.path.basename(item[0]).lower().startswith(('api-ms-win-', 'vcruntime140'))
    or os.path.basename(item[0]).lower() == 'ucrtbase.dll')]
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="USUM OST Tool",
    version=os.path.join(project_root,"build","version_info.txt"),
    icon=os.path.join(source_dir, 'artwork', 'un.ico'),
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="USUM OST Tool",
)
