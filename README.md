# USUM OST Tool V1.3.1

**V1.3.1:** FLACの標準DATEタグ（2017年）を追加し、従来のYEARは保持しました。他の形式や音声は変更していません。

**V1.3（2026年12月30日）:** UI・メタデータ設定の整理、曲名修正、配布バイナリのビルドパス匿名化。

**V1.3 (December 30, 2026):** Updated UI and metadata settings, corrected title names, and normalized developer-specific binary build paths.

**V1.2（2026年12月29日）:** DSP-ADPCM復号処理を共通ネイティブDLLに移し、高速化しました。既定の並列数は4のままです。非ループ曲へのフェードアウト除外・前後の連続無音短縮、曲名表、タグ、ループ、設定は従来通りです。

**V1.2 (December 29, 2026):** DSP-ADPCM decoding now uses a shared native audio-core DLL for faster conversion. The default remains four parallel workers. The non-loop fade exclusion and edge-silence policy, track-name maps, tags, loop processing, and settings are unchanged.

**V1.1 修正版（2026年12月28日）:** 同梱の5言語の曲名対応表が変換時に自動適用され、未登録曲を含めない設定では登録済みの曲だけが出力されるよう修正しました。曲の選択状態も保持されます。

**V1.1 correction (December 28, 2026):** Fixed automatic use of the five bundled track-name tables during conversion, the registered-track-only filter, and track-selection persistence.

[Japanese README](README_ja.md) | [English README](README_en.md)

[Licenses and credits](THIRD_PARTY.md) | [License scope](LICENSE_SCOPE.md) | [Build instructions](BUILD_AND_REPRODUCE.md)


[Build from source / 対応ソースとビルド手順](BUILD_FROM_REPOSITORY.md) · [v1.3.1 release](https://github.com/motini4108n4/USUM-OST-Tool/releases/tag/v1.3.1)
