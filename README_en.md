# USUM OST Tool V1.2

V1.2: Shared native decoder; 58 ALAC tracks took 18.3 s instead of 81.4 s (four jobs, same PC).

**V1.1 correction (December 28, 2026):** Fixed automatic use of the five bundled track-name tables during conversion, the registered-track-only filter, and track-selection persistence.

A Windows application for converting BCSTM audio from Pokémon Ultra Sun and Pokémon Ultra Moon into common audio formats with track names and metadata.

## System requirements

- Windows 10 or later, 64-bit

## How to use

1. Extract the RomFS from your own dumped copy of Pokémon Ultra Sun or Pokémon Ultra Moon using Azahar or a Nintendo 3DS. Copy the `.bcstm` files from `(Title ID)\data\sound` to a folder of your choice.
   - Ultra Sun title ID: `00040000001B5000`
   - Ultra Moon title ID: `00040000001B5100`
2. Keep `USUM OST Tool.exe` and the `_internal` folder together, then launch the EXE.
3. Select the folder containing the source `.bcstm` files.
4. Choose Ultra Sun or Ultra Moon, then set the output format, GUI language, track-name language, track selection, loop options, target playback duration, crossfade, parallel worker count, metadata, and cover art.
5. Start conversion. You can stop a batch in progress from the application.

## Conversion and metadata

- WAV, MP3, ALAC, and FLAC output
- Five GUI and track-name languages
- Manual loop count or automatic loop count based on a target duration
- Loop crossfade and parallel conversion
- Title, artist, album, composer, genre, and track number tags
- Cover art embedding from a usable image

I have included the five track-name tables (jp.txt, en.txt, ko.txt, zh-CN.txt, zh-TW.txt) that I compiled. GUI language and track-name language can be selected independently. Tracks without a translated title use their Japanese title.

## Output location

The application creates an `output` folder in the selected output parent folder and saves converted files there. By default, the parent is the folder containing the EXE. You can select another parent folder using the GUI button. Logs are saved in the `logs` folder beside the EXE.

## Additional notes

- The registered tracks are BGM introduced in Ultra Sun and Ultra Moon or BGM not included in the official Pokémon Sun & Moon Super Music Collection soundtrack.
- Choose whether to include tracks without registered titles in a batch using the corresponding setting.
- Input BCSTM files are always retained. The application removes temporary conversion files.
- When you select a usable cover image, it is embedded in the metadata. If the image is unavailable, the output has no cover. Cover images are not included.
- Settings are saved per user in `%APPDATA%\USUM OST Tool\settings.json`.
- The application contains no game data or converted music. Provide your own files that you are authorized to use.
- If the application does not start, install the [Microsoft Visual C++ x64 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).

## Credits

Code: Codex, Qwen

Track naming, configuration, fixes, and other adjustments: もちち (motiti)

Original UI icon sprite: [baronessfaron / PMDCollab SpriteCollab](https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0800/0003) ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)). I converted and adjusted the sprite into an ICO.

## Licenses

The original application code is licensed under GPL-3.0-or-later. Third-party software and materials are subject to their respective licenses.

- [LICENSE](LICENSE): application license text
- [LICENSE_SCOPE.md](LICENSE_SCOPE.md): license scope
- [THIRD_PARTY.md](THIRD_PARTY.md): third-party license notices and credits
- [BUILD_AND_REPRODUCE.md](BUILD_AND_REPRODUCE.md): build and reproduction instructions
- Inside the Windows x64 distribution ZIP: license texts and notices are included in `LICENSE`, `THIRD_PARTY.md`, and `_internal/licenses/`.
- [Corresponding sources](https://github.com/motini4108n4/USUM-OST-Tool/releases/tag/v1.2-source): application and third-party component sources and build materials.

Rights to game names, trademarks, music and images remain with their respective owners. This is an unofficial fan-made tool.
