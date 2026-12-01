# タスク管理

進捗は実際の動作確認後にチェック。実装と検証を分け、失敗・未確認を記録する。

## P0 — 準備
- [ ] UE Third Person / None / Blueprintプロジェクト新規作成、PIE確認
- [ ] スターター配置、Git初期化、初回コミット、MCP導入・接続診断
- [ ] 使えるMCP機能の読み取り・テストアセット検証、OFPA設定とGit確認
- [ ] L_TestRoomとContent/DustGameの必要フォルダを作成

## P1 — プレイヤーとテスト環境
- [ ] BP_DustCharacterを複製・仮Mesh/カメラ・移動・ジャンプ無効化
- [ ] BP_DustGameModeとレベル設定、PlayerStart
- [ ] HP/ダメージ/回復/死亡通知の単体確認（仮Print String）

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
| 未着手 | P0 | — | 未検証 | UEプロジェクト作成 |
