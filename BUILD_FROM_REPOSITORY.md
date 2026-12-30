# Building from the v1.3.1 source tree

Use the Git tag [v1.3.1](https://github.com/motini4108n4/USUM-OST-Tool/tree/v1.3.1) for the matching application. The corresponding Windows runtime and third-party sources are available in the [v1.3.1 release](https://github.com/motini4108n4/USUM-OST-Tool/releases/tag/v1.3.1). Earlier release assets are unchanged.

## Obtain the matching assets

Download the ZIP files from that release, check each with SHA256SUMS.txt, or run the supplied verifier in a writable PowerShell checkout:

```powershell
.\fetch_release_assets.ps1 -Destination C:\path\to\new-assets
```

The SOURCE_LOCK.json file in the tagged repository records the filenames, fixed versioned URLs, hashes and sizes. The source tag contains the application code and title-table data; generated code and prebuilt dependencies are not checked into Git.

## Build

The application code, title tables and native C source remain under app_source/. Extract the audio corresponding-source archive and rebuild with the documented MSYS2 toolchain; use the separate Python source archive for the locked dependency sources. Follow BUILD_AND_REPRODUCE.md and PRIVACY_BUILD.md. Run app_source/build_release.ps1 with the reviewed runtime and pinned Python. The application source includes the original user-provided icon and its source/credit notices; no cover artwork is included.

The documented build is a functional reproduction. Compiler versions and build timestamps can cause different binary hashes; we do not claim byte-identical rebuilds on arbitrary toolchains. Never use an unchecked runtime binary or disable its integrity checks to force a build. The source/license notices and game-specific limitations in the README files apply.

## 対応ソース・ビルド

このタグは配布した v1.3.1 のアプリソースと曲名対応表に対応します。上記の版別リリースから実行版と第三者対応ソースを取得し、SOURCE_LOCK.json / SHA256SUMS.txt の SHA-256 を確認してから展開してください。ソフトウェアと曲名表の来歴・ライセンスは README、THIRD_PARTY.md と各依存先の同梱通知を参照してください。配布バイナリと任意の環境で再ビルドしたバイナリの完全一致を保証するものではありません。
