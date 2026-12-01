# 吸うな！！ — DustGame / 開発スターター

UE 5.7.4 / Third Person (Variant: None) / Blueprint / Codex。
小さなほこりがロボット掃除機から逃げ、生存時間を競うゲーム。

## 1. セットアップ（最初に読む）

このZIPは既存のUEプロジェクトに追加する開発用ファイル集です。`.uproject`、Blueprint、モデル、MCP本体は含まれません。

1. UE 5.7.4 の Project Browser で Games → Third Person → Blueprint → Variant None を選択。Project Name は `DustGame`、Location は新規プロジェクトを作る親フォルダ。Starter Content は選択可能ならオフ（必要な素材は後から追加）。
2. 作成した `DustGame` を一度開き、PIEでテンプレートが動くことを確認し、保存してエディタを閉じる。
3. このZIPを別の場所に展開し、`DustGameStarter` **の中身**を `DustGame.uproject` と同じ階層へコピーする。隠しファイル `.gitignore`, `.gitattributes`, `.agents` も忘れずに。既存ファイルは内容を確認してから統合する。
4. `Docs/GitWorkflow.md` に従ってGitを初期化し、テンプレート状態をコミットする。Git LFSはまだ不要。
5. `Docs/Setup.md` に従ってMCPを導入・検証する。Codexで `DustGame` フォルダを開く。
6. `Docs/Tasks.md` の P0 から進める。

**UEの新規プロジェクトを先に作る理由:** ZIPを展開した非空フォルダに対する新規作成制約や、二重階層を避けるため。ZIP内のフォルダをそのままUEのプロジェクトとみなさない。

## 2. 完成後の構成（例）

```text
DustGame/
├── DustGame.uproject      # UEが生成
├── AGENTS.md
├── README.md
├── .gitignore
├── .gitattributes
├── .agents/skills/
├── Docs/
├── Scripts/
├── Config/               # UEが生成
├── Content/              # UEが生成
└── Plugins/              # MCP導入時など
```

## 3. 最初のCodex指示

`Docs/FirstPrompt.md` を開き、内容を送信してください。最初は読み取りとセットアップ検証だけで、ゲームロジックの実装は行いません。

## 4. ドキュメント

- `GameDesign.md`: 以前の企画・基本設計書（仕様の基準）
- `Architecture.md`: 実装上の責務と依存関係
- `BlueprintDesign.md`: 実装単位・インターフェースの提案
- `AssetList.md`: 素材・レベルの準備
- `Tasks.md`: 実装順序
- `TestCases.md`: 受入テスト
- `Setup.md`: MCP、OFPA、エディタ準備
- `GitWorkflow.md`: Gitの運用と大容量ファイル対策
- `FirstPrompt.md`: 初回プロンプト
- `References.md`: 公式資料

ゲーム仕様変更は先に設計書へ反映する。未決定事項は仮設定として管理する。
