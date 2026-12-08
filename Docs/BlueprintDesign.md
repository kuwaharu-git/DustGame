# Blueprint 実装設計

基本仕様は [GameDesign.md](GameDesign.md)。以下の新規変数・イベントは実装案。

## 確認した既存実装（2026-12-08）

| 対象 | 実装済みとして読み取れた内容 | 変更点 |
|---|---|---|
| `BP_DustCharacter` | 移動・視点、`Health/MaxHealth = 100`、`AnyDamage → ApplyHealthDelta`、`IsDead`、死亡Dispatcher `CallOnPlayerDied`、デバッグキー入力 | 数値HPを成長レベルに切り替える。死亡通知と既存の移動・視点を再利用 |
| `BP_RobotVacuum`、`E_VacuumState` | 巡回、外側の検知と追跡、離脱時の巡回復帰、内側の吸引で停止、`SuctionTick` による1秒ごとの10ダメージ | 吸引タイマーは残し、1回の有効ヒットで1段階低下させる。難易度適用と停止の入口を追加 |
| `L_TestRoom`、`BP_DustGameMode` | テスト部屋、NavMesh、掃除機1体と巡回地点、プレイヤーを操作できる構成 | テスト用のGameManager、設置ほこり、出現地点を順に追加 |
| 今後のアセット | GameManager、ほこりアイテム、難易度設定、HUD、リザルトに相当するアセットは `Content/DustGame` に未作成 | 新規作成 |

Editorで確認した `Max Walk Speed` のクラス既定値はプレイヤー600、掃除機200 cm/s。新仕様の初期値300、210 cm/sは実装時に設定する。旧PIEログには連続ダメージの試験後、`Died` の後にも `Player Detected` が出た記録がある。全体終了時に敵の行動と新規タイマーを止める入口が必要。

## 実装する順序

最初に「計時とゲーム終了」の `BP_GameManager` を作る。現在の数値HPと既存の死亡Dispatcherを使い、PIEで生存時間が増え、死亡時に最終タイムが一度だけ確定することを確認する。次に敵の停止・再挑戦、成長レベルと吸引、回収、難易度と出現、UIの順に進める。

## 吸引1回と成長レベルをつなぐ

- `BP_DustCharacter` に `GrowthLevel`（Integer、1）、`MaxGrowthLevel`（Integer、暫定4）、`IsInvulnerable`（Boolean、False）、`InvulnerabilityDuration`（Float、調整値）を追加する。既存の `IsDead` を使う。
- 吸引ヒットの入口を `ReceiveSuctionHit` に集約する。掃除機からの既存の通知経路を活用し、`AnyDamage` を使う場合は吸引とデバッグの入口が1回ずつ同じ処理へ届くようにする。旧 `Health` と `GrowthLevel` を同時に減らす経路は作らない。
- 死亡中・無敵中は処理を終了する。Lv.2以上なら1段階低下し、生還回数を1増やして無敵タイマーを開始する。Lv.1なら `IsDead` をTrueにして既存の死亡Dispatcherを1回呼ぶ。
- `SuctionTick` は1本に維持し、吸引範囲から出た場合と死亡時に止める。無敵中の無視はプレイヤー側で行う。連続滞在中に無敵が終わった場合の扱いは仕様確認に合わせて設定する。
- 両者の初期 `Max Walk Speed` をプレイヤー300、掃除機210 cm/sにする。吸引処理とは独立に調整できるようにする。
- 最初のテストはLv.2から開始し、有効ヒットでLv.1、無敵中は同じレベル、次の有効ヒットで死亡通知1回を確認する。

## 回収と成長

- `BP_DustPickup` は `Static Mesh + Sphere Collision`。プレイヤーの接触時に回収済みフラグとCollisionを先に更新し、`CollectDust(Amount: Integer)` を呼んで自身を消す。死亡後やゲーム終了後は回収を受け付けない。
- プレイヤーに `TotalDustCollected`、`GrowthProgress`、`HighestGrowthLevel`、`SuctionSurvivalCount`（Integer）を持たせる。累計収集数と次の成長までの進捗を別に管理する。
- レベル別の必要数と表示スケールはBlueprintの既定値で編集できるようにする。成長・縮小時は表示用メッシュのスケールを更新し、`CapsuleComponent` と歩行速度は固定する。
- まずレベルに手置きしたアイテムで検証し、スポナーは難易度の実装と合わせて追加する。

## 計時とゲーム終了

- `BP_GameManager`（Actor）と `E_GameState`（Title / Playing / Pause / GameOver）を作る。テストでは `BeginPlay` から `StartGame` を呼び、UI追加後は開始操作から呼ぶ。
- `StartGame` は `StartTime` を記録し、既存の死亡Dispatcherを一度だけ購読する。タイマーでゲーム内時刻との差を `SurvivalTime` に反映し、`OnTimeChanged` で通知する。
- 死亡通知を受けた `FinishGame` は `Playing` のときだけ実行する。最終時間とプレイ記録を確定し、敵の `StopGameplay`、プレイヤー入力、成長の無敵タイマー、スポナー、計時を停止する。
- `StopGameplay` は最初に `bActive = False`、次に巡回・吸引タイマーを解除し、AI移動を止める。Overlap、Timer、AI移動の完了処理の入口で `bActive` を確認する。再挑戦ではレベルを読み直す。
- 吸引で死亡通知が発火すると、ダメージ処理から戻る前に掃除機を停止する場合がある。その後の処理が対象を参照する場合は、稼働状態と参照の有効性を再確認する。

## 難易度と出現

- `E_CleaningMode` は通常・集中・強力・最大出力。難易度は `BP_GameManager` の編集可能な構造体配列1つで管理し、経過秒の昇順に0、60、120、180、240、300の6行を持たせる。
- 構造体には `StartSeconds`、`CleaningMode`、`VacuumMaxWalkSpeed`、`DetectionRadius`、`RotationRateYaw`、`SuctionRadius`、`PickupSpawnInterval` を持たせる。速度だけ先に仕様表の値を設定し、ほかは既存値があればそこから始め、段階別に調整する。掃除機の速度には編集可能な上限（初期値330 cm/s）を適用する。
- 時間に対応する最後の行を選び、行が変わったときだけ適用する。清掃モードが同じ120秒・240秒の行でも速度は上がる。範囲を更新したら既に球内にいるプレイヤーの状態も再評価し、タイマーを重複させない。
- 方向転換は `Character Movement` の回転設定とAIの向き方を照合してからYawの調整を反映する。
- `BP_DustSpawner` は指定した出現地点にほこりを生成し、出現間隔の変更時はタイマーを組み直す。同じ地点への重複出現と無制限の蓄積を避けるため、同時出現数の上限を調整項目にする。
- 5分待たずに境界を確認できるよう、テスト用にしきい値を短くした設定で切り替えを検証し、通常値で60秒境界と上限も確認する。

## HUD・リザルト

`WBP_GameHUD` は経過時間を表示する。`WBP_GameOver` に最終生存時間、最高生存時間、累計収集数、最大到達レベル、吸引生還回数、到達した清掃モードを渡す。`BP_GameInstance` は最高生存時間だけを比較・更新する。
