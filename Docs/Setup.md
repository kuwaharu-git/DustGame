# セットアップ

## UE
- 5.7.4 / Games / Third Person / Blueprint / None。英数字名 `DustGame`。
- テンプレートをPIEで動作確認。新規アセットはContent Browserで作る。
- 新規フォルダ `/Game/DustGame/Maps`, `Blueprints/Core`, `Blueprints/Player`, `Blueprints/Enemies`, `Blueprints/Items`, `Input`, `UI`, `Meshes`, `Materials`, `Audio` を必要時に作る。

## One File Per Actor (OFPA)

レベル内のアクターのインスタンスを外部パッケージに分離する。World Partitionでは通常有効済み。非World Partitionレベルで利用する場合は、Editor Preferences → Experimental → Tools の One File Per Actor を有効にし、World Settings → World → Use External Actors をオン、変換を承認して Save All。5.7.4の実画面で項目名・有無を確認する。Macでは環境設定の位置が異なることがある。

変換前にコミット、変換後に `git status` を確認。マップと `Content/__ExternalActors__/`、`Content/__ExternalObjects__/` の関連ファイルを同時にコミットする（実際の保存場所を確認）。Git clone後にマップを開き、Actorが欠落していないか検証する。OFPAはアセット本体やBuiltDataまで分割しない。クック後にはActorがレベルに埋め込まれるため、すべてのファイルが100 MiB未満になる保証はない。

## Codex / UE MCP

候補: https://github.com/db-lyon/ue-mcp （5.7対応・セットアップ要確認）

1. Node.js、利用OS、UE対応バージョン、プラグインのビルド要件をREADMEで確認。Macなら対応Xcode/C++ツールチェーンが必要になる場合がある。
2. エディタを閉じ、Gitで初期状態を保存。第三者プラグインの配布元とインストール内容を確認してからプロジェクトルートで実行する（コマンドはバージョンにより変わるので公式README優先）。

```sh
npx ue-mcp init
```

3. ウィザードでCodexと対象プロジェクトを選び、Editor/Codexを再起動。

```sh
npx ue-mcp doctor
```

4. Codex側のMCP一覧、接続先、利用できるツールを実際に確認する。ローカル接続を使用し、不必要に外部公開しない。認証情報・絶対パス依存設定をコミットしない。
5. まず読み取り: アセット一覧、テンプレートのBPグラフ、レベル情報、ログ。
6. 別のテスト用アセットでノード追加・ピン接続・コンパイル・保存・PIE開始/終了を試す。確認後に不要なテスト用アセットをEditorから削除する。

このZIPではMCP実体や端末固有のconfig.tomlを同梱しない。MCPが失敗したらCodexを設計/手順作成/レビュー担当として使い、手動で実装してよい。実際の環境でまだ動作検証していない。
