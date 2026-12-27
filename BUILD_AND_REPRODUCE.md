# Build and verification

See THIRD_PARTY.md for licenses and provenance. Windows 10/11 uses its system UCRT; install the official Microsoft Visual C++ x64 redistributable if required.

1. Extract the audio corresponding-source ZIP into a writable directory.
   In an MSYS2 UCRT64 shell with GCC 16.2.0-4, binutils 2.47 and make, run
   `bash build_audio_ffmpeg.sh`. The script produces `bin/ffmpeg.exe`,
   `bin/ffprobe.exe` and `bin/libmp3lame-0.dll`.
2. Extract the application source ZIP. Install CPython 3.15.0 x64 and create a
   virtual environment. Install the pinned dependencies with
   `python -m pip install -r requirements-build.txt`.
3. From the extracted application archive, open PowerShell in the app_source directory and run
   `./build_release.ps1 -FfmpegExe <audio-dir>/bin/ffmpeg.exe -FfmpegLicense <audio-dir>/COPYING.LGPLv2.1 -PythonExe <venv>/Scripts/python.exe`.
   The onedir result is `release_candidate/USUM OST Tool/`. The FFmpeg directory
   must contain ffprobe.exe and libmp3lame-0.dll alongside ffmpeg.exe.
4. Launch `USUM OST Tool.exe` with `_internal` beside it. Choose authorized
   input files, use the bundled title maps (or optionally select your own), and supply a cover image if desired.

The build was tested on the installed Windows/MSYS2 environment. Toolchain
versions and upstream source hashes are recorded in AUDIO_BUILD_AND_LICENSES.md
and the audio archive. This is a functional rebuild, not a byte-identical build
claim. Do not distribute the development environment or user inputs.
