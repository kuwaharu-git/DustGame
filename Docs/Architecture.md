# アーキテクチャ

`GameDesign.md` の仕様に沿ったBlueprint構成。レベルに置く `BP_GameManager` 1個がゲーム進行を管理する。

```mermaid
flowchart TD
  GM[BP_DustGameMode] --> P[BP_DustCharacter]
  I[BP_DustPickup] -->|回収を通知| P
  V[BP_RobotVacuum] -->|吸引ヒット| P
  P -->|死亡通知・プレイ記録| M[BP_GameManager]
  M -->|開始・プレイヤーへの反応終了・難易度設定| V
  M -->|出現・停止・出現間隔| S[BP_DustSpawner]
  S -->|生成| I
  M -->|最高生存時間を更新| GI[BP_GameInstance]
  M -->|生存時間・最終結果| W[HUD・リザルト]
  P -->|HP・収集の更新通知| W
```

- `BP_DustCharacter` がほこり残量（HP）、累計収集数、死亡を管理し、吸引と回収によるHPの変化を一元処理する。
- `BP_RobotVacuum` が巡回・追跡・吸引を管理する。清掃モードは難易度の表示・設定に使い、巡回・追跡・吸引の状態とは別のEnumにする。
- `BP_GameManager` はレベル内参照を保持し、死亡通知を一度だけ購読する。生存時間から現在の難易度を選び、変更時だけ掃除機とスポナーに通知する。ゲーム終了時は計時・出現・吸引のタイマーを止め、リザルト用の値を確定する。掃除機は巡回を続ける。
- `BP_DustSpawner` は出現場所と個数を管理し、受け取った間隔でほこりを生成する。`BP_DustPickup` は1個の回収処理を担当する。
- `BP_DustGameMode` は使用するPawn・Controllerを指定する。`BP_GameInstance` は起動中の最高生存時間を保持する。HUDとリザルトは通知や確定済みの値を表示する。
- タイトル中はタイマー、敵移動、ほこりの出現を待機させる。再挑戦は同じレベルの読み直しで初期化する。プレイ中の参照は開始時に取得し、レベル検索を毎フレーム行わない。

## コンテンツ命名

`BP_` Blueprint、`WBP_` Widget、`E_` Enum、`IA_` Input Action、`IMC_` Mapping Context、`SM_` Static Mesh、`M_` Material、`MI_` Material Instance、`L_` Level。
