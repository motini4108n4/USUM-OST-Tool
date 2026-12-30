# Third-party components

| Component | Use and terms | Source |
|---|---|---|
| FFmpeg 9.1 | External CLI, LGPL-2.1-or-later; no GPL/nonfree features enabled | https://ffmpeg.org/releases/ffmpeg-9.1.tar.xz |
| LAME 3.100 | Replaceable DLL for MP3, GNU Library GPL v2 or later | https://sourceforge.net/projects/lame/files/lame/3.100/ |
| MinGW-w64 / winpthreads | Windows runtime, per-file notices | https://github.com/mingw-w64/mingw-w64 |
| GCC 16.2.0 runtime | Runtime library exception and GPLv3 | https://gcc.gnu.org/pub/gcc/releases/gcc-16.2.0/ |
| Mutagen 1.48.1 | In-process tags, GPL-2.0-or-later | https://pypi.org/project/mutagen/ |
| CPython 3.15.0 | Interpreter, PSF and bundled notices | https://www.python.org/downloads/release/python-3150/ |
| Pillow 13.0.0 | Images, HPND and bundled notices | https://pypi.org/project/Pillow/ |
| PyInstaller 6.22.3 | Packaging, GPL with bootloader exception | https://pyinstaller.org/en/stable/license.html |
| vgmstream r2168 | BCSTM/DSP port, original permission notice retained | https://github.com/vgmstream/vgmstream/tree/r2168 |

Tcl/Tk, OpenSSL, SQLite, zlib-ng, libffi, bzip2, XZ, Zstandard, mpdecimal and
build dependencies have their own notices in `app_source/licenses` in the
source package and `_internal/licenses` in the Windows package. The separate
Python source archive contains versioned sources and vgmstream references.
See BUILD_AND_REPRODUCE.md and AUDIO_BUILD_AND_LICENSES.md for provenance and build notes.

V1.2 also contains `pmd_audio_core.dll`, a project-authored native implementation of the existing vgmstream-derived DSP recurrence (GPL-3.0-or-later, retaining the original vgmstream permission notice). Corresponding C source/header, build script and license notices are in `app_source/native/` in the application source archive; the runtime license notices are in `_internal/licenses/`. The native core is built using GCC/MSYS2 UCRT64 as above, depending on the Windows system Kernel32/UCRT only. No external audio libraries are newly bundled.


## Icon / UI sprite

- Ultra Necrozma sprite: **baronessfaron** (PMDCollab SpriteCollab).
- Source: https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0800/0003
- Creator credit: https://github.com/PMDCollab/SpriteCollab/blob/master/sprite/0800/0003/credits.txt
- Sprite contribution license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), see [SpriteCollab README](https://github.com/PMDCollab/SpriteCollab/blob/master/README.md).
- Modification: converted and resized into ICO by motiti (noncommercial fan project). The sprite is not relicensed under the application GPL; underlying Pokemon characters and trademarks remain the property of their owners.
- No album cover artwork (including encrypted artwork), game audio, ROM or keys are distributed.
- Title maps: created and contributed by motiti (five languages). Individual game and track names remain attributable to their respective owners.

Microsoft Visual C++ runtime and UCRT binaries are not bundled. Windows 10/11 supplies UCRT; obtain the official x64 Visual C++ Redistributable if needed: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist.
