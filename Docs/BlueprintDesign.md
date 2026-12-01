# Blueprint 実装設計（提案）

詳細なゲーム仕様は `GameDesign.md`。数値は仮。実際のノード・ピンはUE 5.7.4で確認する。

## BP_DustCharacter : Character
- Third Person Characterを複製し、移動・視点を維持。ジャンプ入力を解除。Spring Arm/Cameraを調整。プレイヤー外観は球体で仮実装。
- Float Health=100, MaxHealth=100, WalkSpeed, DashSpeed, DashCost=5, DashDuration, DashCooldown。Bool IsDashing, IsDead。Timer Handle DashTimer/CooldownTimer。
- 関数 ApplyHealthDelta(Delta: Float): Clamp(Health+Delta,0,MaxHealth)、値変化時OnHealthChanged(Current,Max)、0到達時一度だけOnPlayerDied。死亡後の変更禁止。Event AnyDamage は負のDeltaへ、Heal(Amount) は正のDeltaへ委譲。
- IA_Dash Started → プレイ中・HP>DashCost・クールダウンを確認 → HP消費 → BP_DustPickup を生成（回復3）→ Max Walk SpeedをDashSpeedへ → Timerで復帰。長押しで連続発動しない。
- 見た目だけHP比率に応じたScale（Timelineは後で追加）。Capsule Collisionは固定。死亡時に入力とダッシュTimerを停止。
- Dispatcher OnHealthChanged(Current,Max), OnPlayerDied。

## BP_RobotVacuum : Character
- Capsule、仮円柱Mesh、DetectionSphere、SuctionSphere。AI Controller Class/Auto Possess AIを確認。NavMesh Bounds Volume、Pキー可視化で経路確認。
- E_VacuumState = Patrol / Chase / Suction。PatrolPoints（Actor配列）、PatrolIndex、TargetActor、SuctionDamage=10、SuctionInterval=1.0、Timer Handle、bActive。
- Patrol: 有効な巡回地点にAI Move To。到着後に次へ。失敗時は短い待機後に再試行。空配列は停止・警告。
- Chase: 検知対象へ移動。外側EndOverlapで巡回復帰（内側状態も確認）。Suction: 移動停止、内側に対象がいる間だけ単一TimerでApply Damage。範囲外、死亡、ゲーム終了時にTimer解除。
- Move Toの完了コールバックでは現在の状態を再確認してから次の命令を発行する。

## BP_DustPickup : Actor
- Static Mesh + Sphere Collision。RecoveryAmount=10（ドロップ時は3）、bCollected=false。
- Playerのみ回収。bCollected/Collisionを先に更新してHealし、Destroy Actor。ゲーム終了後は回収不可。ダッシュ生成品は短時間回収無効（暫定、調整要）。

## BP_GameManager : Actor
- E_GameState = Title / Playing / Pause / GameOver。SurvivalTime=0、計時Timer、Player参照、HUD参照、Enemy参照（まず1体）。
- StartGame: 初期値表示、状態Playing、計時開始、敵開始。
- 計時: 例えば0.1秒ごとのTimerでゲーム内経過時間から更新（ポーズ時間を含めない）。OnTimeChanged(Time)。
- FinishGame: Playing時のみ実行。GameOverへ変更、タイマー・敵・入力停止、GameInstance BestTime更新、結果Widget表示。OnGameStateChanged(State)。
- Pause/Resume: Set Game Pausedと入力モード切替。Escで再開する経路を確認（Pause中入力設定またはボタン）。リスタート前にPause解除、Open Level。

## BP_DustGameMode : GameModeBase
- Default Pawn Class = BP_DustCharacter。対象レベルのGameMode設定を確認。

## BP_GameInstance : GameInstance
- BestTime (Float, 0)。UpdateBestTime(Time) でMax。Project SettingsのGame Instance Class設定が必要。SaveGameは初期対象外。

## Widgets
- WBP_Title: 開始ボタン。WBP_GameHUD: HP、分:秒、Shiftヒント。WBP_GameOver: 今回/ベスト、再挑戦、タイトル。WBP_Pause: 再開、タイトル（暫定）。
- ロジックをWidgetに持たせない。Dispatcher/明示的なUpdate関数で更新。再作成時の多重Bindに注意。

## 未決定・調整
WalkSpeed、DashSpeed、DashDuration、DashCooldown、回収無効時間、Collision半径、カメラ、レベル縮尺、巡回地点。仮値を設定したら記録し、PIEで確認。AI Move To/NavMeshの授業範囲は確認。物理吸引・囮・難易度上昇・複数敵はMVP完成後。
