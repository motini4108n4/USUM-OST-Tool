# Build and verification

See THIRD_PARTY.md for licenses and provenance. Windows 10/11 uses its system UCRT; install the official Microsoft Visual C++ x64 redistributable if required.

1. Extract the audio corresponding-source ZIP into a writable directory.
   In an MSYS2 UCRT64 shell with GCC 16.2.0-4, binutils 2.47 and make, run
   `bash build_audio_ffmpeg.sh`. The script produces `bin/ffmpeg.exe`,
   `bin/ffprobe.exe` and `bin/libmp3lame-0.dll`.
2. Extract the application source ZIP. Install CPython 3.15.0 x64 and create a
   virtual environment. Install the pinned dependencies with
   `python -m pip install -r requirements-build.txt`.
3. Use the same MSYS2 UCRT64 GCC 16.2.0 toolchain to build the shared native audio core (ABI 1). The application build script runs `app_source/native/build_native.ps1` automatically; pass `-GccExe <path-to-gcc.exe>` if the compiler is elsewhere. Optionally pass `-NativeCoreDll <path-to-reviewed-pmd_audio_core.dll>` to reuse an already-built ABI-compatible binary.
4. From the extracted application archive, open PowerShell in the app_source directory and run
   `./build_release.ps1 -FfmpegExe <audio-dir>/bin/ffmpeg.exe -FfmpegLicense <audio-dir>/COPYING.LGPLv2.1 -PythonExe <venv>/Scripts/python.exe`.
   The onedir result is `release_candidate/USUM OST Tool/`. The FFmpeg directory
   must contain ffprobe.exe and libmp3lame-0.dll alongside ffmpeg.exe. The native DLL is bundled under `_internal/pmd_audio_core.dll`.
   Synthetic regression: after building with GCC, run `python app_source/native/test_native.py` from the extracted root. Reviewed native binary SHA256: `9281b3562b6edf2448fe8296da28def9b47a5acce3492d29df0686912c6cd900` (GCC 16.2.0, x64 UCRT, C11, -O3, -fno-fast-math; source rebuilds can differ in PE timestamps).
5. Launch `USUM OST Tool.exe` with `_internal` beside it. Choose authorized
   input files, use the bundled title maps (or optionally select your own), and supply a cover image if desired.

The build was tested on the installed Windows/MSYS2 environment. Toolchain
versions and upstream source hashes are recorded in AUDIO_BUILD_AND_LICENSES.md
and the audio archive. This is a functional rebuild, not a byte-identical build
claim. Do not distribute the development environment or user inputs.


## Distribution binary preparation

See PRIVACY_BUILD.md in the application source ZIP for the post-build source-path normalization and SHA256 verification. Keep the normalized FFmpeg, ffprobe and LAME files together.

V1.3.1 sets the window title and header to V1.3.1 and embeds PE version 1.3.1.0 from app_source/build/version_info.txt.

The V1.3 release was re-tested with both game editions in all four formats. Representative decoded PCM, metadata, geometry and file names match the reviewed V1.2 candidate after the version update.
