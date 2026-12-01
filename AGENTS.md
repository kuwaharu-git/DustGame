# DustGame — Codex instructions

## Project
- UE 5.7.4 / Third Person (None) / Blueprint-first / single-player.
- プレイヤーはほこり。掃除機から逃げるエンドレスサバイバル。生存時間がスコア。
- `Docs/GameDesign.md` が基本仕様。`Docs/BlueprintDesign.md` は実装提案。矛盾や未確定事項は報告し、勝手に仕様を変えない。

## Non-negotiable rules
- ゲームロジックはBlueprint。C++、Behavior Tree、追加プラグイン、UEバージョン変更は事前承認。MCP自体のビルドはゲームロジックとは区別する。
- 授業の技術を優先し、説明できるシンプルな構成にする。
- `.uasset` / `.umap` を直接バイナリ編集しない。Editor/MCPの対応操作のみ使用する。
- MCPが利用不可、あるいは機能不足なら、具体的な手動操作手順を提示する。未実行を成功と報告しない。
- 既存のアセット・ノード・ピン・型を実際に確認してから編集する。無関係な変更、破壊的変更、複数エージェントによる同一アセット編集を避ける。
- `Content/DustGame/` に新規アセットを整理する。テンプレートは可能な限り保持し、複製を改造する。
- Blueprint Classを優先し、Level Blueprint依存、Event Tick、Get All Actors Of Classの乱用を避ける。Timer、Event Dispatcher、関数を使う。
- HP変更と終了処理は一元化。ダッシュや吸引のTimerを終了時に停止し、二重回収・二重死亡を防ぐ。
- Git LFSは導入しない（必要時に相談）。OFPA外部パッケージはレベルと一緒に管理する。Gitの履歴書き換え・push・commitはユーザー指示なしに行わない。

## Workflow
1. `Docs/Tasks.md` から対象タスクを選び、関連仕様・テストを読む。
2. Gitの状態、エディタ接続、既存アセットを読み取り確認。
3. 対象アセット、実装計画、テスト方法、変更範囲を提示。
4. 小さな単位でMCPを利用して編集。ノード接続を整理しコメントを追加。
5. コンパイル、グラフ再取得、保存、PIEで動作検証。Editorログも確認。
6. `Docs/Tasks.md` とテスト結果を更新し、変更ファイル・処理・検証済み/未検証・手動確認手順を報告。

## Skills
- 設計時: `$ue-blueprint-design`
- Blueprint変更時: `$ue-blueprint-implement`
- レビュー・受入テスト時: `$ue-blueprint-review`
- レベル制作時: `$ue-level-design`
- 不具合調査時: `$ue-debug`

## Completion
コンパイル成功だけでは完了ではない。PIEで期待結果を確認し、失敗・未検証を明記する。ユーザーがグラフを読んで説明できる状態にする。
