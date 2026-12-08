# タスク管理

進捗は実際の動作確認後にチェック。実装と検証を分け、失敗・未確認を記録する。

## P0 — 準備
- [x] UE Third Person / None / Blueprintプロジェクト新規作成、PIE確認
- [x] スターター配置、Git初期化、初回コミット、MCP導入・接続診断
- [x] 使えるMCP機能の読み取り・テストアセット検証、OFPA設定とGit確認
- [x] L_TestRoomとContent/DustGameの必要フォルダを作成

## P1 — プレイヤーとテスト環境
- [x] BP_DustCharacterを複製・仮Mesh/カメラ・移動・ジャンプ無効化
- [x] BP_DustGameModeとレベル設定、PlayerStart（GameMode適用とプレイヤー出現を確認。PlayerStartの配置は未確認）
- [x] HP/ダメージ/回復/死亡通知の単体確認（仮Print String）

## P2 — 掃除機
- [ ] BP_RobotVacuum、E_VacuumState、NavMesh、巡回
- [ ] 検知と追跡、外側Overlap離脱、吸引範囲とTimer
- [ ] HPが減る・脱出で停止・死亡後停止をPIE確認

## P3 — ゲーム進行とオリジナル機能
- [ ] BP_GameManagerとE_GameState、計時・停止・リスタート
- [ ] ダッシュ、HP消費、速度復帰、クールダウン
- [ ] BP_DustPickup、通常/ドロップ回復、二重回収防止
- [ ] HPに応じたメッシュのスケール変更

## P4 — UI
- [ ] HUD、Dispatcher、初期値・更新
- [ ] GameInstance設定、ベスト記録、タイトル、結果、ポーズ
- [ ] 再挑戦で初期化、ベスト維持、再起動でリセット

## P5 — 仕上げ
- [ ] L_Room、家具、ナビゲーション、モデル、マテリアル
- [ ] ゲームバランス、演出、UI調整
- [ ] 全受入テスト、授業の採点基準照合、提出方法・パッケージ動作確認

## 変更記録
| 日付 | タスク | 変更アセット | コンパイル/PIE結果 | 未検証・次の作業 |
|---|---|---|---|---|
| 2026-12-01 | P0 準備確認 | — | コンパイル・PIE未実施。既存ログでUE 5.7.4と`Lvl_ThirdPerson`のWorld Partition初期化を確認 | テンプレートと初回コミットを確認。外部Actor 65件・外部Object 2件を追跡済み。Git index 264件の最大は20.03 MiB。UE MCPは未登録。次はテンプレートのPIEと入力設定確認、MCP導入判断、`L_TestRoom`の準備。 |
| 2026-12-01 | P0 MCP接続確認 | — | UE 5.7.4とue-mcp 1.4.15のローカル接続を確認。`Lvl_ThirdPerson`、キャラクターとコントローラのEvent Graph、`IMC_Default`と`IMC_MouseLook`を読み取り。PIE・コンパイル未実施。 | このチャットの内蔵ツール一覧には未反映。次はテンプレートのPIEとテスト用アセットでの編集・保存検証。 |
| 2026-12-01 | P0 テストレベル作成 | `Content/DustGame/L_TestRoom.umap` | レベルの保存を確認。キャラクターBlueprintは作成報告あり、保存ファイルは未確認。PIE・コンパイル結果は未確認。 | Blueprintを保存して親クラスと移動・視点入力の引き継ぎを確認する。次に `L_TestRoom` で操作を検証する。 |
| 2026-12-01 | P1 キャラクター複製の確認 | `Content/DustGame/BP_DustCharacter.umap` | 同名のレベルと外部パッケージを確認。キャラクターBlueprintの保存ファイルとコンパイル・PIE結果は未確認。 | Content Browserで同名レベルを改名し、`BP_ThirdPersonCharacter` を複製・コンパイルして保存する。 |
| 2026-12-01 | P1 キャラクターBlueprint保存確認 | `Content/DustGame/BP_DustCharacter.uasset` | 保存ファイルとEditorログのBlueprint生成クラスを確認。コンパイル・PIE結果は未確認。 | `L_TestRoom` に `BP_DustGameMode` を適用し、移動と視点をPIEで確認する。旧同名レベルの `.umap` は見つからず、外部パッケージは残存。 |
| 2026-12-01 | P1 GameMode設定・仮メッシュ | `BP_DustGameMode`、`L_TestRoom`、`BP_DustCharacter` | Editorログで `BP_DustCharacter` のコンパイル実行と、`L_TestRoom` が `BP_DustGameMode_C` でPIEを開始したことを確認。箱への変更はユーザー報告。 | 箱の出現、WASD移動、マウス視点を目視確認する。ジャンプ無効化後にT01を実施する。 |
| 2026-12-01 | P1 基本操作の確認（T01） | `BP_DustCharacter`、`BP_DustGameMode`、`L_TestRoom` | `L_TestRoom` で箱の出現、WASD移動、マウス視点、Spaceでジャンプしないことをユーザーが確認。EditorログでBlueprintのコンパイル実行とPIE起動を確認。 | 次はプレイヤー単体でHPの増減、上下限、死亡通知を確認する。 |
| 2026-12-01 | P1 ダメージ単体テスト調査 | `BP_DustCharacter`（読み取り確認） | PIEログでダメージ30ごとにHPが130、160、190と増加。MCPで `Health - Delta` と `Max (Float)` 2個の配線を確認。 | `Health + Delta` と `Clamp (Float)`（0〜MaxHealth）へ修正し、PIEで70、40、10、0を確認する。 |
| 2026-12-08 | P1 ダメージ・HP下限の確認 | `BP_DustCharacter` | PIEログでダメージ30ごとにHPが70、40、10、0となり、追加ダメージでも0を維持することを確認。 | 次はHPが0になったときの死亡通知を一度だけ出す。回復とHP上限の動作は未確認。 |
| 2026-12-08 | P1 死亡時の表示を確認 | `BP_DustCharacter` | PIEログでHPが70、40、10と減り、続いて `Died` が1回出たことを確認。 | このログからは追加キー入力、Dispatcherの受信、回復・HP上限の動作は確認できない。次はP2で掃除機の1地点移動を試す。 |
