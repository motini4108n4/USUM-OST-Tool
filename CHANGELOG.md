# Changelog

## V1.2

- 共通ネイティブDLLを使用した音声復号の高速化。4並列で58曲をALACに変換した同一PC上の試験では81.4秒から18.3秒に短縮。実際の速度は環境・設定によって異なります。
- Shared native decoder. In a same-PC test using four parallel jobs, converting 58 tracks to ALAC took 18.3 seconds instead of 81.4 seconds. Actual performance varies with hardware and settings.

## V1.1

- Retains the five-language GUI, independent track-name language, persistent
  settings, custom metadata and cover selection, looping and parallel conversion.
- Replaces the candidate's external audio runtime with a locally built,
  audio-focused FFmpeg/ffprobe and a replaceable LAME DLL.
- Includes motiti’s five title maps and credited fan icon. No cover artwork, game audio, ROMs, or keys are included.

- **V1.1 correction (December 28, 2026):** Fixed automatic use of the five bundled track-name tables during conversion, the registered-track-only filter, and track-selection persistence.
