# USUM OST Tool V1.3.1

**V1.3.1:** Adds the standard FLAC DATE field (2017), retaining YEAR. Other formats and audio are unchanged.

**V1.3 (December 30, 2026):** Updated interface and metadata settings, corrected title names, and normalized developer-specific build paths.

**V1.2 (December 29, 2026):** DSP-ADPCM decoding now uses a shared native audio-core DLL for faster conversion. The default remains four parallel workers. The non-loop fade exclusion and edge-silence policy, track-name maps, tags, loop processing, and settings are retained.

**V1.1 correction (December 28, 2026):** Fixed automatic use of the five bundled track-name tables during conversion, the registered-track-only filter, and track-selection persistence.

A Windows application for converting BCSTM audio files from Pokémon Ultra Sun and Pokémon Ultra Moon into common audio formats with track names and metadata.

## System requirements

- Windows 10 or later, 64-bit

## How to use

1. From your own legally obtained copy of Pokémon Ultra Sun or Pokémon Ultra Moon, extract the ROMFS with Azahar or a Nintendo 3DS. Copy the `.bcstm` files in `(Title ID)\data\sound` to a folder of your choice.
   - Ultra Sun title ID: `00040000001B5000`
   - Ultra Moon title ID: `00040000001B5100`
2. Keep `USUM OST Tool.exe` and its `_internal` folder together, then launch the EXE.
3. Select the folder containing the source `.bcstm` files.
4. Choose Ultra Sun or Ultra Moon. Set the output format, GUI language, track-name language, track selection, loop options, target duration, crossfade, parallel worker count, metadata, and cover-art options as needed.
5. Start conversion. You can stop an active batch from the application.

## Supported conversion and metadata

- WAV, MP3, ALAC, and FLAC output
- Five GUI languages and five independent track-name languages
- Manual loop count or automatic loop count based on a target duration
- Optional loop crossfade and parallel conversion
- Title, artist, album, composer, genre, and track-number tags
  - The composer presets list the four game-wide music staff members (Minako Adachi,Go Ichinose,Junichi Masuda,Tomoaki Oga), with None and Custom options available. The initial genre is Soundtrack in every UI language.
  - References: [developer fan meeting](https://www.4gamer.net/games/383/G038332/20180512011/) and [transcribed game credits](https://docs.pokeamice.com/credits/usum/).
- Optional cover-art embedding from an available image

The five title maps (jp.txt, en.txt, ko.txt, zh-CN.txt and zh-TW.txt) that I compiled are bundled and detected automatically. You may optionally provide your own authorized title-map folder. The GUI language and track-name language are separate settings. The selected track name is used for both the output filename and the title tag. A track without a translated title falls back to its Japanese title and is noted in the log.

## Output location

The application creates an `output` folder inside the selected output-parent folder. The default parent is the folder containing the EXE. You can choose another parent folder in the GUI. Logs are saved in a `logs` folder beside the EXE.

## Additional notes

- Registered track names cover BGM introduced in Ultra Sun and Ultra Moon and BGM absent from the official "Pokémon Sun & Moon Super Music Complete" soundtrack.
- The setting for tracks without a registered title controls whether those tracks are included in a batch.
- Input BCSTM files are always kept. Temporary conversion files are cleaned up by the application.
- Cover art is embedded when a usable image is selected. If no image is available, the output has no cover image. Cover art is not bundled.
- Settings are saved per user under `%APPDATA%\USUM OST Tool\settings.json`.
- The application package does not include game files, extracted audio, or converted music. Users must provide files they are authorized to use.

## Credits

Code: Codex, Qwen

Track naming, configuration, fixes, and other adjustments: もちち/motiti (Tw: @motini4108n4)


## Artwork and dependencies

Cover artwork is not included. Please prepare your own image that you are authorized to use, and select it in the application. If the app does not start, install the [official Microsoft Visual C++ x64 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).

## Licenses

See [THIRD_PARTY.md](THIRD_PARTY.md), [LICENSE](LICENSE), and [LICENSE_SCOPE.md](LICENSE_SCOPE.md). Build instructions: [BUILD_AND_REPRODUCE.md](BUILD_AND_REPRODUCE.md).

Non-looping tracks (including the existing one-shot exceptions) never receive a fade. Continuous silence at either edge of at least one second is shortened to 0.5 seconds, using an all-channel PCM16 peak threshold of ±32 (about -60.2 dBFS). Internal silence, looping tracks, and loop boundaries are unchanged. Entirely silent files are preserved.


[Build from source / 対応ソースとビルド手順](BUILD_FROM_REPOSITORY.md) · [v1.3.1 release](https://github.com/motini4108n4/USUM-OST-Tool/releases/tag/v1.3.1)


