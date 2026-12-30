# Changelog

## V1.3.1

- Adds the standard FLAC DATE field while retaining YEAR. Audio and other format tags are unchanged.


## V1.3

- Unified the interface layout and composer/genre controls.
- Corrected track names, and normalized embedded compiler source paths in the distributed audio runtime.
- Retained native DSP decoding and existing conversion settings.

## V1.2

- Shared native C DSP-ADPCM decoding kernel (ABI 1); original Python decoder remains a fallback when the DLL is missing/incompatible or for non-DSP codecs.
- Retains four default workers, the existing audio processing and loop/non-loop policy. Window title and header show V1.2.
- Local regression: 58/58 full registered tracks match the previous PCM and metadata, and match the existing Ultra Sun and Moon output sets.


## V1.1

- Non-loop tracks never fade; >=1 s edge silence is shortened to 0.5 s with a conservative all-channel PCM16 threshold. Loop tracks and mid-track silence are unchanged.

- Fix bundled title-map auto-detection in conversion, enforce the registered-track
  filter when unregistered tracks are disabled, and retain manual track selection.
  All five bundled title languages are supported. Version number is unchanged.

- Retains the five-language GUI, independent track-name language, persistent
  settings, custom metadata and cover selection, looping and parallel conversion.
- Replaces the external audio runtime with a locally built,
  audio-focused FFmpeg/ffprobe and a replaceable LAME DLL.
- Includes motiti’s five title maps and credited fan icon. No cover artwork, game audio, ROMs, or keys are included.
