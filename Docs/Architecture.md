# アーキテクチャ

`GameDesign.md` の基本構成を維持した実装提案。レベル内の BP_GameManager 1個がゲーム進行を管理し、GameModeはクラス設定、GameInstanceは起動中のベスト記録を担当。

```mermaid
flowchart TD
  GM[BP_DustGameMode] --> P[BP_DustCharacter]
  M[BP_GameManager] --> P
  M --> GI[BP_GameInstance]
  V[BP_RobotVacuum] -->|Apply Damage| P
  I[BP_DustPickup] -->|Heal| P
  P -->|Spawn Actor| I
  P -->|OnHealthChanged / OnPlayerDied| M
  M -->|HUD update| H[WBP_GameHUD]
  M --> O[WBP_GameOver]
  M --> T[WBP_Title / WBP_Pause]
```

- GameManagerはプレイヤー参照を開始時に取得・保持し、Dispatcherに一度だけBind。HUDは初期値を取得してから変更通知を購読する（実装はManager経由でも直接購読でもよいが重複不可）。
- プレイ開始前は計時・敵の移動と吸引を開始しない。ゲーム終了時に停止する。ポーズ・再開は同じ状態管理を経由する。
- レベルはまず `L_TestRoom`（テスト用）で試し、最終的に `L_Room`。タイトルは同じレベル内Widget方式を暫定採用。リスタートはOpen Levelでレベル状態を作り直す。
- 敵の検知・吸引は内外のOverlapを個別管理。吸引範囲の状態を優先し、タイマーや移動要求を重複発行しない。
- 参照は明示的に注入するか、開始時に取得してキャッシュ。毎フレーム検索しない。

## コンテンツ命名
`BP_` Blueprint、`WBP_` Widget、`E_` Enum、`IA_` Input Action、`IMC_` Mapping Context、`SM_` Static Mesh、`M_` Material、`MI_` Material Instance、`L_` Level。
