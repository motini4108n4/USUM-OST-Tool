# USUM OST Tool V1.1

『ポケットモンスター ウルトラサン・ウルトラムーン』のBCSTM音声を、曲名やタグ情報を付けて一般的な音声形式へ変換するWindows向けアプリです。

## 動作環境

- Windows 10以降、64ビット

## 使い方

1. 自分で吸い出したウルトラサンまたはウルトラムーンから、AzaharまたはNintendo 3DS実機でRomFSを抽出します。`(タイトルID)\data\sound` フォルダー内の`.bcstm`ファイルを任意の場所へコピーします。
   - ウルトラサンのタイトルID: `00040000001B5000`
   - ウルトラムーンのタイトルID: `00040000001B5100`
2. `USUM OST Tool.exe`と`_internal`フォルダーを同じ場所に置いたまま、EXEを起動します。
3. 変換元の`.bcstm`ファイルが入ったフォルダーを選択します。
4. ウルトラサン／ウルトラムーン、出力形式、GUI表示言語、曲名の言語、曲の選択、ループ設定、目標再生時間、クロスフェード、並列処理数、メタデータ、カバーアートを設定します。
5. 変換を開始します。処理中の一括変換はアプリから停止できます。

## 変換機能とメタデータ

- WAV、MP3、ALAC、FLACへの変換
- GUI表示と曲名出力の5言語対応
- 手動ループ回数、または目標時間に合わせた自動ループ回数
- ループのクロスフェードと並列変換
- タイトル、アーティスト、アルバム、作曲者、ジャンル、トラック番号のタグ
- 利用可能な画像を使ったカバーアートの埋め込み

自分が作成した5言語の曲名対応表（jp.txt、en.txt、ko.txt、zh-CN.txt、zh-TW.txt）を同梱しています。GUIと曲名の言語は独立して設定でき、翻訳がない曲は日本語の曲名を使用します。

## 出力先

選択した出力先親フォルダーの中に`output`フォルダーを作成し、変換したファイルを保存します。既定の親フォルダーはEXEと同じ場所です。GUIのボタンから別の親フォルダーを選択できます。ログはEXEと同じ場所の`logs`フォルダーに保存されます。

## 補足

- 曲名データが登録されているファイルは、ウルトラサン・ウルトラムーンで新たに追加されたBGM、または公式の「ポケモン サン・ムーン スーパーミュージック・コンプリート」に未収録のBGMです。
- 曲名が登録されていない曲を一括変換に含めるかどうかは、画面上の該当設定で選択できます。
- 入力したBCSTMファイルは常に保持されます。一時変換ファイルはアプリが削除します。
- 使用可能なカバー画像を選択すると、タグに埋め込まれます。画像が見つからない場合はカバーなしで出力します。カバー画像は同梱していません。
- 設定はユーザーごとに`%APPDATA%\USUM OST Tool\settings.json`へ保存されます。
- このアプリにはゲームデータ、変換済み楽曲は含まれません。自分で吸い出したファイルを用意してください。
- 起動しない場合は [Microsoft Visual C++ x64 再頒布パッケージ](https://learn.microsoft.com/ja-jp/cpp/windows/latest-supported-vc-redist) をインストールしてください。

## クレジット

コード: Codex, Qwen

曲名設定、設定内容、修正など: もちち（motiti）

UIアイコンの原画: [baronessfaron / PMDCollab SpriteCollab](https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0800/0003)（[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)）。自分でICOに変換・調整しました。

## ライセンス

アプリの自作コードは GPL-3.0-or-later です。第三者ソフトウェアや素材には各ライセンスが適用されます。

- [LICENSE](LICENSE)：アプリのライセンス本文
- [LICENSE_SCOPE.md](LICENSE_SCOPE.md)：ライセンスの適用範囲
- [THIRD_PARTY.md](THIRD_PARTY.md)：第三者ライセンスとクレジット
- [BUILD_AND_REPRODUCE.md](BUILD_AND_REPRODUCE.md)：ビルド・再現手順
- Windows x64配布ZIP内：`LICENSE`、`THIRD_PARTY.md`、`_internal/licenses/`にライセンス・通知を収録しています。
- [対応ソース一式](https://github.com/motini4108n4/USUM-OST-Tool/releases/tag/v1.1-source)：アプリおよび第三者コンポーネントのソース、ビルド資料。

ゲームの名称・商標・楽曲・画像等の権利は各権利者に帰属します。本ツールは非公式のファン制作物です。
