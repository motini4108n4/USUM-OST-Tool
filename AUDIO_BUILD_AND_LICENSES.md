# Audio runtime build and notices

The release bundles locally built FFmpeg 9.1 and ffprobe as separate
processes, with a replaceable libmp3lame-0.dll next to them. The FFmpeg
configuration disables GPL, nonfree, networking, autodetection, assembly and
unneeded codecs. FFmpeg reports LGPL-2.1-or-later. LAME 3.100 is distributed
under the GNU Library GPL version 2 or later, with its full COPYING text.
The application uses Mutagen for tags and cover art.

## Sources and build

The audio_source directory contains the upstream source review archives,
the build script, LAME's one-line export fix and license texts. FFmpeg's
original release was obtained from https://ffmpeg.org/releases/ffmpeg-9.1.tar.xz
and its detached signature was verified with the official fingerprint
FCF986EA15E6E293A5644F10B4322F04D67658D8. LAME was obtained from
https://sourceforge.net/projects/lame/files/lame/3.100/.
source-provenance.json records original and review archive hashes and the
removed image/test fixtures. The review archives omit media fixtures.

On Windows x64, use MSYS2 UCRT64 with gcc 16.2.0-4, binutils 2.47-3,
make and the usual MSYS shell tools. Place the contents of audio_source in a
writable directory and run `bash build_audio_ffmpeg.sh` from UCRT64.
The script builds LAME as a DLL, then statically links FFmpeg's own libraries
and winpthreads. It writes bin/ffmpeg.exe, bin/ffprobe.exe and
bin/libmp3lame-0.dll. Replace the LAME DLL with a compatible modified build to
use a modified library. The only LAME source modification is recorded in
lame-export.patch and applied by the build script. No FFmpeg source patches
were applied. The build is not claimed to be byte-identical across machines.

The `msys2-gcc-recipe` directory contains the GCC 16.2.0-4 MSYS2 recipe
and patches from commit 982b29084494c55c69d5e7c776df531af77ce35c.
The `msys2-mingw-recipes` directory contains the CRT, headers and winpthreads
recipes and patches with their individual commit IDs and hashes. They identify
the installed MinGW-w64 revision 4564ee4b5063097bf747af3a3f8270a28adff820,
whose source is included. The build uses the installed MSYS2 libraries.
The GCC runtime source is the libgcc subtree of
https://gcc.gnu.org/pub/gcc/releases/gcc-16.2.0/; its original archive
SHA-512 was checked against gcc-source.sha512. GCC runtime exception,
MinGW-w64 and winpthreads notices are included. Consult the upstream file
notices for individual terms. The audio binaries import Windows UCRT and system
DLLs. The final PyInstaller package omits Microsoft runtime DLLs; users may install the official redistributable separately.

The application build uses build_release.ps1 with the generated
bin/ffmpeg.exe and audio_source/COPYING.LGPLv2.1. Keep ffprobe.exe and the
LAME DLL next to ffmpeg.exe. See THIRD_PARTY.md and LICENSE_SCOPE.md for license and asset notes.

## Distribution path normalization

The release uses the normalized audio binaries. See PRIVACY_BUILD.md and privacy-binaries.json in the application source package and the corresponding audio source for reproducibility.
