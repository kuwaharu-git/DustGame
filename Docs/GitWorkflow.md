# Git運用（LFSなしから開始）

`.gitignore` は指定の github/gitignore UnrealEngine.gitignore をベースにし、OS・ローカル設定を追加。元素材と意図的に生成したBuiltDataを保持する例外を追加している。BuiltDataが不要なら例外を外してよい。プラグインがバイナリのみで再ビルド不可の場合は、その配布条件と再導入手順を別途確認する。

## 初期化

UEプロジェクトのルート (`DustGame.uproject` がある場所) で実行。既にgit管理されていればinit不要。

```sh
git init -b main
git add .
python3 Scripts/check_git_sizes.py
git diff --cached --stat
git commit -m "chore: initialize UE5 project and development kit"
```

Windowsで `python3` がない場合は `py -3`。GitHubは空のprivateリポジトリ推奨（READMEなどを生成しない）。自分でURLを確認して remote 登録・push。

```sh
git remote add origin <自分のリポジトリURL>
git push -u origin main
```

## 日常作業
- 機能単位のコミット。例 `feat: implement vacuum patrol`。編集前にGit statusと対象BPを確認する。
- Save All / Compile → PIE → Git status → 関連ファイルをadd → サイズチェック → diff --cached --stat → commit。
- `.uasset`/`.umap` はバイナリ扱い（LFSなし）。同じBPを複数ブランチ/エージェントで同時編集しない。Blueprint Diffでレビューする。
- Revision ControlのEditor接続は必須ではない。Git CLIでも管理可能。UEからの保存は必須。
- `Config/`, `Content/`, `.uproject`、必要なPluginソース/設定、Docs、Skillsを追跡する。生成キャッシュや秘密情報は除外。

## ファイル容量
GitHubは100 MiB超を拒否し、50 MiB超で警告する。小規模ゲームではまずLFSなし。通常Gitでも過去のバイナリが履歴に残り、リポジトリが肥大化する点に注意。

`Scripts/check_git_sizes.py` はGit indexの全blobを検査する（警告50 MiB超、失敗100 MiB超）。**現在のindexだけ**を検査するため、過去のcommitに存在した巨大ファイルまでは検出しない。commit前に実行する。push前に新しいcommitに巨大blobを残していないか確認する。

- OFPAを有効化して外部Actorを分割する。マップや外部パッケージを一緒に追跡。詳細はSetup.md。
- 100 MiB超を見つけたらコミット前に解像度、不要素材、レベル分割を検討。
- 既にコミットした巨大blobは後の削除だけでは履歴から消えない。未pushなら履歴修正、共有履歴なら事前相談。履歴書き換えは自動実行しない。
- LFSが必要になった場合のみ対象と利用量・請求条件を確認して導入。`.gitattributes` のbinary設定との競合を確認する。

## 参考
- https://github.com/github/gitignore/blob/main/UnrealEngine.gitignore
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- https://dev.epicgames.com/documentation/unreal-engine/one-file-per-actor-in-unreal-engine?lang=ja
