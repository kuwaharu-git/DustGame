# Blueprint 実装設計

基本仕様は [GameDesign.md](GameDesign.md)。以下の新規変数・イベントは実装案。

## 確認した既存実装（2026-12-08）

| 対象 | 実装済みとして読み取れた内容 | 変更点 |
|---|---|---|
| `BP_DustCharacter` | 移動・視点、`Health/MaxHealth = 100`、`AnyDamage → ApplyHealthDelta`、`IsDead`、死亡Dispatcher `CallOnPlayerDied`、デバッグキー入力 | 既存の数値HP処理に回復をつなぎ、現在のHPを見た目に反映する |
| `BP_RobotVacuum`、`E_VacuumState` | 巡回・追跡・吸引、`SuctionTick` による1秒ごとの10ダメージ、死亡後の巡回復帰 | 現在の吸引を再利用し、今後は段階別の難易度設定を受け取る |
| `L_TestRoom`、`BP_DustGameMode`、`BP_GameManager` | NavMeshと巡回地点、計時・死亡時の確定、Rキーの再挑戦 | 設置ほこり、出現地点、難易度設定を順に追加 |
| 今後のアセット | ほこりアイテム、難易度設定、HUD、リザルト | 新規作成 |

Editorで確認した `Max Walk Speed` のクラス既定値はプレイヤー600、掃除機200 cm/s。難易度実装時に仕様の初期値300、210 cm/sを適用する。

## 実装する順序

計時・死亡時の確定・巡回復帰・Rキー再挑戦は確認済み。次はほこりの回収とHP回復を1個で試す。続けて見た目の大きさ、難易度と出現、UIの順に進める。

## 吸引とHP

- 既存の `SuctionTick → Apply Damage → AnyDamage → ApplyHealthDelta` を再利用する。吸引の仮値は1秒に10。吸引範囲から出たときと死亡時にタイマーを解除する。
- `ApplyHealthDelta` がHPを0から `MaxHealth` の範囲に収める。0で既存の `IsDead` を有効にし、死亡Dispatcherを一度だけ呼ぶ。

## 回収と成長

- `BP_DustPickup` は `Static Mesh + Sphere Collision`。接触相手が生存中のプレイヤーなら回収済みフラグとCollisionを先に更新し、`CollectDust(Amount: Float)` を呼んで自身を消す。回復量はエディタで変更できるようにする。
- `CollectDust` は `ApplyHealthDelta` に正の値を渡す。リザルト用の `TotalDustCollected`（Integer）は回収した個数を記録する。現在のHPは増減するため、累計収集数は別に持つ。
- HP連動用の表示コンポーネントは `DustMesh`。基準の箱は一辺40 cm（100 cmのCubeにスケール0.4）、カプセル半径20・半高24 cm、カメラアーム180 cm。箱の基準位置は相対Z=-4 cmで、底をカプセルの底に合わせる。回収・検知・吸引も再確認する。
- `UpdateDustAppearance` が開始時とHP更新時に表示用の `DustMesh` を調整する。HP 0〜`MaxHealth` を `MinDustMeshScale` 0.2〜`MaxDustMeshScale` 0.4に対応させ、箱の底をカプセルの底に合わせる。スケールの上下限はエディタで調整できる。カプセルと歩行速度は固定する。
- まずレベルに手置きしたアイテム1個で、ダメージを受けてから回収するとHPが増えること、HP上限、二重回収防止を確認する。スポナーは難易度と合わせて追加する。

## 計時とゲーム終了

- `BP_GameManager`（Actor）と `E_GameState`（Title / Playing / Pause / GameOver）を作る。テストでは `BeginPlay` から `StartGame` を呼び、UI追加後は開始操作から呼ぶ。
- `StartGame` は `StartTime` を記録し、既存の死亡Dispatcherを一度だけ購読する。タイマーでゲーム内時刻との差を `SurvivalTime` に反映し、`OnTimeChanged` で通知する。
- 死亡通知を受けた `FinishGame` は `Playing` のときだけ実行する。最終時間とプレイ記録を確定し、プレイヤー入力、スポナー、計時を停止する。掃除機には `EndPlayerInteraction` を通知する。
- `EndPlayerInteraction` は最初に再検知・再吸引を無効にし、`SuctionTick` を解除して追跡対象をクリアする。追跡中・吸引中なら既存の `ResumePatrol` を使って巡回へ戻す。すでに巡回中なら現在の巡回を続ける。リザルト中もワールドは動かし、再挑戦でレベルを読み直す。
- 吸引で死亡通知が発火すると、ダメージ処理から戻る前に追跡対象がクリアされる場合がある。その後の処理が対象を参照する場合は、プレイヤーへの反応が有効かと参照の有効性を再確認する。

## 難易度と出現

- `E_CleaningMode` は通常・集中・強力・最大出力。難易度は `BP_GameManager` の編集可能な構造体配列1つで管理し、経過秒の昇順に0、60、120、180、240、300の6行を持たせる。
- 構造体には `StartSeconds`、`CleaningMode`、`VacuumMaxWalkSpeed`、`DetectionRadius`、`RotationRateYaw`、`SuctionRadius`、`PickupSpawnInterval` を持たせる。速度だけ先に仕様表の値を設定し、ほかは既存値があればそこから始め、段階別に調整する。掃除機の速度には編集可能な上限（初期値330 cm/s）を適用する。
- 時間に対応する最後の行を選び、行が変わったときだけ適用する。清掃モードが同じ120秒・240秒の行でも速度は上がる。範囲を更新したら既に球内にいるプレイヤーの状態も再評価し、タイマーを重複させない。
- 方向転換は `Character Movement` の回転設定とAIの向き方を照合してからYawの調整を反映する。
- `BP_DustSpawner` は指定した出現地点にほこりを生成し、出現間隔の変更時はタイマーを組み直す。同じ地点への重複出現と無制限の蓄積を避けるため、同時出現数の上限を調整項目にする。
- 5分待たずに境界を確認できるよう、テスト用にしきい値を短くした設定で切り替えを検証し、通常値で60秒境界と上限も確認する。

## HUD・リザルト

`WBP_GameHUD` は経過時間を表示する。HPも表示候補とする。`WBP_GameOver` に最終生存時間、最高生存時間、累計収集数、吸引生還回数、到達した清掃モードを渡す。最高到達HPの表示と吸引生還回数の数え方は仕様確認事項。`BP_GameInstance` は最高生存時間だけを比較・更新する。
