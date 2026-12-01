# ゲーム企画・基本設計書「吸うな！！」

## 1. ゲーム概要

| 項目 | 内容 |
|---|---|
| タイトル | 吸うな！！（仮） |
| ジャンル | 3Dサバイバルアクション |
| プレイ人数 | 1人 |
| ゲームエンジン | Unreal Engine 5.7.4 |
| テンプレート | Third Person / None |
| 開発方式 | Blueprint |
| 視点 | 床に近い三人称視点 |
| 舞台 | 家具が配置された部屋 |
| クリア条件 | なし（エンドレス形式） |
| 終了条件 | ほこりの残量が0になる |
| 評価指標 | 生存時間 |

### コンセプト

プレイヤーは小さなほこりとなり、部屋を掃除するロボット掃除機から逃げ続ける。

掃除機に近づくと吸引され、徐々に自身のほこりが失われる。ダッシュすることで逃げられるが、その際にも自身のほこりを消費する。

逃げることと、自身のほこりを維持することのバランスを取りながら、より長い時間生き残ることを目指す。

## 2. ビジュアルデザイン

### 2.1 世界観

- 日常的な部屋を、ほこりの視点から見た世界として表現する。
- 家具や日用品が巨大に見えるスケール感。
- 床に近いカメラによる没入感。
- デフォルメされた親しみやすいデザイン。
- 明るい室内と、脅威となるロボット掃除機の対比。

### 2.2 オブジェクト

| オブジェクト | デザイン・役割 |
|---|---|
| プレイヤー：ほこり | 灰色の毛玉状のキャラクター。残量に応じて見た目の大きさが変化する。 |
| 敵：ロボット掃除機 | 円盤状の掃除機。部屋を巡回し、プレイヤーを発見すると追跡する。 |
| アイテム：落ちているほこり | 小さな毛玉。接触することで回収でき、ほこり残量を回復する。 |
| ステージ：部屋 | ソファ、テーブル、棚などを配置。家具を利用して逃げられる構造にする。 |

### 2.3 ステージ構成案

```mermaid
flowchart TB
    subgraph Room[部屋：上面の概念配置]
        direction TB
        subgraph North[部屋の奥]
            direction LR
            Sofa[ソファ] ~~~ Dust1[ほこり] ~~~ Shelf[棚]
        end
        subgraph Center[中央]
            direction LR
            P1[巡回地点1] ~~~ Table[テーブル] ~~~ P2[巡回地点2]
        end
        subgraph South[手前]
            direction LR
            Start[プレイヤー開始地点] ~~~ Dust2[ほこり] ~~~ Vacuum[掃除機・巡回地点3]
        end
        North ~~~ Center ~~~ South
        P1 -. 巡回 .-> P2
        P2 -. 巡回 .-> Vacuum
        Vacuum -. 巡回 .-> P1
    end
```

※概念配置であり、実際の座標・縮尺・巡回経路はレベル制作時に決定する。

最初は部屋を1つだけ制作する。家具を障害物として配置し、掃除機との距離や逃走経路を考えるゲーム性を持たせる。

## 3. ゲームシステム

### 3.1 プレイヤーの操作

| 操作 | キー | 内容 |
|---|---|---|
| 移動 | WASD | 前後左右に移動 |
| 視点操作 | マウス | カメラの回転 |
| ダッシュ | Left Shift | 一時的に移動速度を上昇 |
| ポーズ | Esc | ゲームの一時停止 |

Third Personテンプレートの移動・視点操作を利用する。ジャンプは初期仕様では使用しない。

### 3.2 ほこり残量（HP）

プレイヤー自身のほこりの量をHPとして管理する。

| イベント | HPの変化（仮） |
|---|---:|
| ゲーム開始 | 100 |
| 掃除機による吸引 | -10 / 秒 |
| ダッシュ | -5 / 回 |
| 通常のほこりを回収 | +10 |
| ダッシュで落としたほこりを回収 | +3 |
| HPが0になる | ゲームオーバー |

HPは0〜MaxHealthの範囲で管理する。残量に応じてプレイヤーのメッシュの大きさを変化させる。初期実装では衝突判定のサイズは固定とする。

### 3.3 ダッシュ

自身のほこりを消費することで、一時的に高速移動できる。

```mermaid
flowchart TD
    A[ダッシュキー入力] --> B{HPとクールダウンの確認}
    B -->|使用可能| C[HPを消費]
    B -->|使用不可| H[通常移動]
    C --> D[ほこりをその場に生成]
    D --> E[移動速度を上昇]
    E --> F[一定時間経過]
    F --> G[通常速度に戻す]
    G --> H
```

生成したほこりは回収可能とする。ただし、消費量より回復量を少なくし、無限にHPを回復できないようにする。クールダウンや生成直後の再取得防止はプレイテストで調整する。

### 3.4 ロボット掃除機

| 状態 | 動作 |
|---|---|
| Patrol | 部屋の中を巡回する |
| Chase | プレイヤーを追跡する |
| Suction | プレイヤーを吸引する |

```mermaid
stateDiagram-v2
    state "巡回" as Patrol
    state "追跡" as Chase
    state "吸引" as Suction
    [*] --> Patrol
    Patrol --> Chase: プレイヤーを検知
    Chase --> Patrol: プレイヤーを見失う
    Chase --> Suction: 吸引範囲に入る
    Suction --> Chase: 吸引範囲から出る
```

移動には `AI Move To` と `NavMesh` を使用する。状態管理にはEnumを利用する。

### 3.5 吸引処理

掃除機にはプレイヤーを検知する範囲と、実際に吸引する範囲を設定する。Sphere Collisionを2つ使用する。

```mermaid
flowchart TB
    subgraph Detection[外側：検知範囲]
        direction TB
        Detect[プレイヤー検知・追跡開始]
        subgraph Suction[内側：吸引範囲]
            Damage[継続ダメージ]
            Vacuum[ロボット掃除機]
        end
    end
    Detect --> Damage
```

```mermaid
flowchart TD
    A[Begin Overlap] --> B[吸引タイマー開始]
    B --> C[一定間隔でApply Damage]
    C --> D[プレイヤーのHP減少]
    D --> E{HPが0か}
    E -->|Yes| F[ゲームオーバー・タイマー停止]
    E -->|No| G[次のタイマー実行]
    G --> C
    H[End Overlap] --> I[吸引タイマー停止]
```

物理的に掃除機へ引き寄せる処理は追加機能とし、初期段階では継続ダメージのみ実装する。

## 4. ゲーム進行設計

```mermaid
stateDiagram-v2
    state "タイトル画面" as Title
    state "プレイ中" as Playing
    state "ポーズ" as Pause
    state "リザルト画面" as GameOver
    [*] --> Title
    Title --> Playing: ゲーム開始
    Playing --> Pause: 一時停止
    Pause --> Playing: 再開
    Playing --> GameOver: HPが0になる
    GameOver --> Playing: リスタート
    GameOver --> Title: タイトルに戻る
```

### スコア管理

- ゲーム開始からの生存時間を計測する。
- 生存時間をHUDに表示する。
- ゲームオーバー時に計測を停止する。
- ベストスコアをGameInstanceで管理する。
- リスタート時にHP、時間、オブジェクトの状態を初期化する。

GameInstanceによるベストスコア保持はゲーム起動中のみとし、永続保存は初期仕様に含めない。

## 5. UIデザイン

### 5.1 ゲームプレイ画面

```mermaid
flowchart TB
    subgraph Screen[ゲームプレイ画面]
        direction TB
        subgraph Top[画面上部]
            direction LR
            HP[左上：ほこり残量 75 / 100] ~~~ Time[右上：生存時間 01:24]
        end
        World[中央：三人称カメラ・ほこり・家具・掃除機]
        Hint[右下：SHIFT ダッシュ]
        Top ~~~ World ~~~ Hint
    end
```

| 表示要素 | 配置 | 内容 |
|---|---|---|
| HPバー | 左上 | 現在のほこり残量・最大HP |
| 生存時間 | 右上 | 分:秒形式 |
| 操作ガイド | 右下 | ダッシュキー |

### 5.2 リザルト画面

```mermaid
flowchart TB
    subgraph Result[リザルト画面]
        direction TB
        Heading[吸われてしまった！ / GAME OVER]
        subgraph Scores[スコア]
            direction LR
            Current[生存時間：02:38] ~~~ Best[ベストスコア：03:12]
        end
        Retry[もう一度挑戦する]
        Back[タイトルに戻る]
        Heading ~~~ Scores ~~~ Retry ~~~ Back
    end
```

## 6. Blueprint設計

### 6.1 全体構成

```mermaid
flowchart TD
    Vacuum[BP_RobotVacuum]
    Player[BP_DustCharacter]
    Pickup[BP_DustPickup]
    Manager[BP_GameManager]
    Instance[BP_GameInstance]
    HUD[WBP_GameHUD]
    Result[WBP_GameOver]
    Title[WBP_Title]

    Vacuum -->|Apply Damage| Player
    Pickup -->|HP回復| Player
    Player -->|Spawn Actor| Pickup
    Player -->|HP変更通知| HUD
    Player -->|死亡通知| Manager
    Manager -->|生存時間更新| HUD
    Manager -->|ゲーム終了| Result
    Manager -->|ベストスコア管理| Instance
    Instance -->|ベストスコア取得| Result
    Title -->|ゲーム開始| Manager
```

### 6.2 Blueprint一覧

| Blueprint | 親クラス | 責務 |
|---|---|---|
| BP_DustCharacter | Character | プレイヤー操作・HP管理。既存のThird Person Characterを複製・改造する。 |
| BP_RobotVacuum | Character | 巡回・追跡・吸引 |
| BP_DustPickup | Actor | ほこりの取得・回復 |
| BP_GameManager | Actor | ゲーム進行・時間管理 |
| BP_DustGameMode | GameModeBase | 使用するプレイヤー等の指定 |
| BP_GameInstance | GameInstance | ベストスコア保持 |
| WBP_GameHUD | UserWidget | プレイ中の情報表示 |
| WBP_Title | UserWidget | タイトル画面 |
| WBP_GameOver | UserWidget | リザルト画面 |

### 6.3 主な変数

| Blueprint | 変数 | 型 | 用途 |
|---|---|---|---|
| DustCharacter | Health | Float | 現在のHP |
| DustCharacter | MaxHealth | Float | 最大HP |
| DustCharacter | WalkSpeed | Float | 通常移動速度 |
| DustCharacter | DashSpeed | Float | ダッシュ速度 |
| DustCharacter | IsDashing | Boolean | ダッシュ中の判定 |
| DustCharacter | DashCost | Float | ダッシュ消費量 |
| RobotVacuum | VacuumState | Enum | 掃除機の状態 |
| RobotVacuum | SuctionDamage | Float | 吸引ダメージ |
| RobotVacuum | PatrolPoints | Actor Array | 巡回地点 |
| RobotVacuum | TargetActor | Actor | 追跡対象 |
| DustPickup | RecoveryAmount | Float | HP回復量 |
| GameManager | SurvivalTime | Float | 生存時間 |
| GameManager | GameState | Enum | ゲーム進行状態 |
| GameInstance | BestTime | Float | 最高生存時間 |

### 6.4 Event Dispatcher

授業で学習したEvent Dispatcherを利用して、ゲームロジックとUIの表示処理を分離する。

```mermaid
sequenceDiagram
    participant V as RobotVacuum
    participant P as DustCharacter
    participant H as GameHUD
    participant G as GameManager
    participant I as GameInstance
    participant R as GameOver

    V->>P: Apply Damage
    P->>P: HPを計算
    P->>H: OnHealthChanged
    H->>H: HP表示を更新
    alt HPが0より大きい
        P->>P: プレイ継続
    else HPが0
        P->>G: OnPlayerDied
        G->>G: 時間計測を停止
        G->>I: ベストスコアを更新
        G->>R: リザルト画面を表示
    end
```

| Dispatcher | 発行元 | 用途 |
|---|---|---|
| OnHealthChanged | DustCharacter | HP表示の更新 |
| OnPlayerDied | DustCharacter | ゲーム終了通知 |
| OnTimeChanged | GameManager | 生存時間表示の更新 |
| OnGameStateChanged | GameManager | ゲーム進行状態の変更通知 |

## 7. 使用技術・既習内容との対応

今回の制作では、授業で学習したBlueprintの機能を中心に使用する。

| 使用技術 | 用途 |
|---|---|
| Enhanced Input | プレイヤー操作 |
| Character Movement | 移動・ダッシュ |
| Static Mesh | オブジェクトの表示 |
| Collision / Overlap | 検知・吸引・アイテム取得 |
| Branch | 条件分岐 |
| Enum | ゲーム・掃除機の状態管理 |
| Array | 巡回地点の管理 |
| Custom Event | 処理の分割 |
| Timer | 吸引・時間計測 |
| Timeline | メッシュの大きさの変化 |
| AI Move To | 掃除機の移動 |
| NavMesh | 掃除機の移動可能範囲 |
| Apply Damage | HP減少 |
| Spawn Actor | ほこりの生成 |
| Destroy Actor | ほこりの消滅 |
| Event Dispatcher | Blueprint間のイベント通知 |
| GameInstance | ベストスコア保持 |
| Widget Blueprint | UI制作 |
| Open Level | リスタート |

C++、Behavior Tree、複雑な物理演算などは初期段階では使用しない。

### 参考教材

- 第1〜5回：[Unreal Engine 5の教科書 ゲーム開発入門編 第一巻](https://zenn.dev/daichi_gamedev/books/unreal-engine-tutorial)（無料範囲）
- 第6回以降：[Design a Puzzle Adventure Game in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/design-a-puzzle-adventure-game-in-unreal-engine)（トラップ、敵、ダッシュなどの応用）
- 第9回：[GameInstance & Event Dispatcher](https://game-development-course-docs.vercel.app/docs/game-development/game-instance/)
- 第9回：[教科書 第二巻](https://zenn.dev/daichi_gamedev/books/unreal-engine-tutorial-2/viewer/animation-animationblueprint)（Chapter 13、14、16、17、20）
- 第10回：[ゲーム実装のワークフロー](https://game-development-course-docs.vercel.app/docs/game-development/game-implementation-workflow/)
- [ボーンデジタル 教材書籍](https://www.borndigital.co.jp/book/9784862465863/)

AI Move To・NavMeshについては公式教材のDesigner 08を参考にする。実際の授業で扱った範囲は要確認。

## 8. 採点基準との対応

| No. | 採点基準 | 対応する機能 | 優先度 |
|---|---|---|---|
| 1 | プレイヤー操作 | 移動・ダッシュ | 必須 |
| 2 | 位置関係による処理 | 吸引・ほこり回収 | 必須 |
| 3 | 時間経過による処理 | 継続ダメージ・時間計測 | 必須 |
| 4 | 連続的な変化 | 掃除機の移動・大きさの変化 | 必須 |
| 5 | 出現・消失 | ほこりの生成・回収 | 必須 |
| 6 | 計算・集計 | HP・生存時間 | 必須 |
| 7 | 状態によるルール変化 | ダッシュ・掃除機の状態 | 必須 |
| 8 | 個別の状態管理 | 複数の掃除機の状態管理 | 追加 |
| 9 | 情報提示・更新 | HUD | 必須 |
| 10 | 視覚的な演出 | 吸引・ダッシュエフェクト | 追加 |
| 11 | プレイの区切り | ゲームオーバー | 必須 |
| 12 | 初期状態への復元 | リスタート | 必須 |

- 基本仕様の達成目標：10 / 12項目
- 加点合計の目標：100点
- 評点上限適用後の想定評点：80 / 80点

配布資料「2026年度 後期 ゲーム開発 定期試験 採点基準」によると、各項目10点、任意の8項目で満点となる。一つの機能が複数基準を満たす場合も加点される。採点漏れに備えて10項目を目標とする。実際の得点は完成した動作と教員の判定による。テンプレート由来の機能だけで加点されるかは資料に明記されていない。

## 9. 開発ロードマップ

```mermaid
flowchart TD
    A[Phase 1：プロジェクト準備] --> B[Phase 2：掃除機の実装]
    B --> C[Phase 3：基本ゲームシステム]
    C --> D[Phase 4：オリジナル機能]
    D --> E[Phase 5：UI・ゲーム進行]
    E --> F[Phase 6：ビジュアル・仕上げ]
```

### Phase 1：プロジェクト準備

- [ ] Third Personテンプレートでプロジェクト作成
- [ ] テスト用レベルの作成
- [ ] プレイヤーをほこりに変更
- [ ] カメラ・移動速度の調整

### Phase 2：掃除機の実装

- [ ] 掃除機Blueprintの作成
- [ ] NavMeshの配置
- [ ] 巡回処理
- [ ] プレイヤーの検知・追跡
- [ ] 吸引範囲の判定

### Phase 3：基本ゲームシステム

- [ ] HP管理
- [ ] 継続ダメージ
- [ ] GameManagerの作成
- [ ] 生存時間の計測
- [ ] ゲームオーバー処理

### Phase 4：オリジナル機能

- [ ] ダッシュ処理
- [ ] ダッシュによるHP消費
- [ ] ほこりの生成・回収
- [ ] HPによる大きさの変化

### Phase 5：UI・ゲーム進行

- [ ] HUDの作成
- [ ] Event Dispatcherによる表示更新
- [ ] GameInstanceの作成
- [ ] リザルト画面
- [ ] タイトル・リスタート処理

### Phase 6：ビジュアル・仕上げ

- [ ] ほこりの3Dモデル制作
- [ ] 掃除機の3Dモデル制作
- [ ] 家具・ステージ制作
- [ ] エフェクト・効果音
- [ ] ゲームバランス調整
- [ ] 採点基準に基づく動作確認

## 10. 追加機能候補

基本機能の完成後、制作時間に余裕があれば実装する。

| 機能 | 内容 | 難易度 |
|---|---|---|
| 吸引力 | プレイヤーを掃除機に引き寄せる | 中 |
| 囮 | ダッシュで落としたほこりを掃除機が追跡する | 中 |
| 難易度上昇 | 生存時間に応じて掃除機が高速化する | 低 |
| 掃除機の追加 | 一定時間ごとに掃除機が増える | 中 |
| 安全地帯 | 家具の下など、掃除機が侵入できない場所 | 低〜中 |
| サイズによる通行制限 | 小さいほこりだけが通れる隙間 | 中 |
| スコアの永続保存 | SaveGameによる記録 | 低〜中 |

## 11. 開発方針

- 授業で学習した技術を中心に実装する。
- テンプレートの既存機能を積極的に活用する。
- ゲームロジックとUIの責務を分離する。
- 採点基準を満たす機能を優先する。
- ビジュアル制作は基本システムの完成後に行う。

HP・移動速度・ダメージ量などの数値は仮設定とし、プレイテスト後に調整する。実際の授業で扱った範囲や制作期間によって、追加機能の実装範囲を調整する。

**最初の完成目標は、球体のプレイヤーが円柱の掃除機から逃げ続けられるゲームを作ること。** その状態でゲームとして成立させ、後からオリジナルのモデルや演出に置き換える方針とする。
