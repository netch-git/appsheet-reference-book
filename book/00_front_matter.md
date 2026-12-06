# 巻頭特集：古い情報に振り回されないための準備ガイド

## 本書の使い方

AppSheetの解説記事やYouTube動画を頼りに左ナビゲーションを探しても、`UX` や `Behavior` といったタブはどこにも見当たらない。検索上位に残る2022年〜2023年頃の日本語ブログのスクリーンショットと、目の前に開いている現行エディタの画面構造は別物になっているためだ。

迷子になるのは操作ミスではない。2023年以降の再編でエディタ全体が現行UI（New Editor）へ置き換わり、パソコン向けの `Desktop mode` や新しい入力構文、統合データベースの `AppSheet Database`、さらにGemini連携が標準機能へ組み込まれた。古い記事の画面配置を現在の9大メニューへ脳内で変換できない限り、どの解説書を読んでも最初の5分で手が止まる。

架空のサンプルアプリを1本だけ作って終わる入門書の型を本書は採らない。日常業務で現場がぶつかる具体的な詰まりと運用事故を起点に、現行エディタ全メニューと裏側の動作仕様を引ける実務辞典として編纂した。最初から通読してもよいし、手元の開発で壁に突き当たった瞬間に本特集末尾の「最速逆引きインデックス」から該当章へ飛べばそのまま復旧と設計修正に入れる。

---

## 巻頭-1：なぜ従来の入門書やYouTube動画どおりに操作できないのか

数年にわたる段階的なUI刷新と機能整理により、従来の日本語解説で当たり前とされた設定画面の場所と記述ルールの大半が変わった。現行エディタへの移行後も一部メニューやアカウント設定には旧エディタ（Legacy Editor）へ一時的に戻すトグルが残っており、公式ヘルプでさえ外部サービス連携の一部に旧画面の説明を併記する箇所がある。そのためWeb検索で拾う情報には新旧2世代の記述が混在し、同じアプリ設定を説明しているのにまったく違うタブ名を指す混乱が消えない。

メニューの引っ越し以上に厄介なのが、廃止・非推奨化された仕様や既定値の変更を知らずに古いサンプルコードをコピーしてしまう事故だ。実務で特に踏まれやすい変更点を次の表にまとめる。

| 対象機能・項目 | 旧仕様・旧解説の内容 | 現行の標準仕様と実務での影響 | 参照先 |
| :--- | :--- | :--- | :--- |
| 動的入力パラメータ | `INPUT("名前", 既定値)` 関数を使ってダイアログ入力を受ける | **`INPUT()` は非推奨**。アクション設定の `Advanced > Inputs` に入力定義を追加し、`[_INPUT].[入力名]` で参照する | 第13章・第16章 |
| ログインユーザー名 | `USERNAME()` で操作者の表示名を取得する | 多数の認証プロバイダで空文字（Blank）を返す非推奨挙動になったため、必ず **`USEREMAIL()`** を主軸にする | 第14章・第24章 |
| Googleドライブ画像URL | `https://drive.google.com/uc?export=view&id=...` 形式で直リンクを貼る | 2024年5月以降仕様制限により表示不能となるケースが続出。相対ファイルパス指定または公開ホストURLへ移行する | 第9章・第23章 |
| 自動化処理 | `Behavior > Workflow` や `Reports` から通知・PDF生成を組む | **`Automation`（Bots／Events／Processes／Tasks）へ完全統合**された。スケジュール実行や分岐もすべてBot側で組む | 第17章・第18章 |
| PCブラウザ表示UI | スマホ画面を拡大したレガシーUI、またはDashboardで並列配置する | 新規アプリでは **`Desktop mode`（`Settings > Views > General`）が標準ON**。一覧と詳細の並列表示になる一方、アクション連続実行の打ち切り条件などが旧UIと異なる | 第11章・第16章 |
| 空値比較モード | 意識せずデフォルト設定のまま比較式を書く | `Settings > Data > Expressions` の **`Blank value comparison mode`** が `Legacy` だとクライアントとサーバー（Bot等）で空値比較の結果が食い違う | 第4章・第12章 |
| サブスクリプション体系 | Enterprise Standard プランを前提とした権限比較表 | Enterprise Standardは廃止され、**Core と Enterprise Plus の2軸**に統合された（Google Workspace大部分のプランにCoreを同梱） | 第1章 |

とりわけ現場で地雷になりやすいのが `INPUT()` から `[_INPUT]` への刷新と、`Desktop mode` の標準化だろう。古い記事のままデータ変更アクションへ `INPUT("Notes", "")` と書くと現行仕様が推奨する `[_INPUT].[Notes]` 構文と衝突するうえ、同一アクションや同一タスク内では両者を併用できない。新記法の `[_INPUT].[Amount]` を使う場面でも `[Amount] + [_INPUT].[Amount]` のように他列や演算とネストして書くとユーザー入力ダイアログ自体が開かなくなる制約があるため、実カラム側には `[_INPUT].[Amount]` 単独で渡す作りに変えなければならない。

`Desktop mode` の標準ONも見た目だけの問題で済まない。PC上で一覧画面の左ペインと詳細画面の右ペインが並列表示される仕様へ変わったことで、従来「1画面1View」を前提に組んでいた画面遷移用のグループ化アクション（`Grouped: execute a sequence of actions`）が意図どおりに最後まで走らない現象が増えた。現行デスクトップUIと新モバイルフレームワーク上では連続アクションの途中に別のViewへ移動するナビゲーション系アクションが1つでも入ると、最初の遷移を実行した時点で後続アクションが打ち切られる。知らなければ半日悩む罠だ。

---

## 巻頭-2：旧エディタ（Legacy）⇄ 現行エディタ（New）メニュー・用語完全対照表

現行エディタの左ナビゲーションは `Data`・`App`・`Actions`・`Automation`・`Chat apps`・`Intelligence`・`Security`・`Settings`・`Manage` の9項目に整理された。古い技術ブログや過去の社内引き継ぎ資料で旧メニュー名に出くわしたときも、下記の対照表を引けば現行エディタの場所へ数秒で辿り着ける。

<!-- [図0-1] 旧エディタのタブ群から現行エディタの左ナビ9項目への再編マップ -->

| 旧エディタ（Legacy UI） | 現行エディタ（New Editor） | 主な中身・解説記事との読み替えポイント |
| :--- | :--- | :--- |
| `Data > Tables` / `Columns` / `Slices` | `Data` | 1つの統合データパネルに集約された。テーブル選択と列プロパティ編集が同一画面内で連動する |
| `Data > User Settings` | `Data` 画面内の `Options` 配下 | 端末ローカル保存のユーザー設定テーブル。独立タブではなくDataナビゲーションから開く |
| `Regenerate Structure`（ボタン） | `Regenerate schema` | スプレッドシート側の列追加・削除をAppSheetへ再読み込みさせるボタン名称が変更された |
| `UX > Views` | `App > Views` | 画面のレイアウト定義と項目順制御。左ペインでPrimary／Menu／Other／Systemに分類表示される |
| `UX > Format Rules` | `App > Format Rules` | 条件付き書式・文字色・アイコン装飾の設定場所 |
| `UX > Brand` | `Settings > Theme & brand` | アプリカラー、アプリアイコン、起動画面（Launch image）、ヘッダーロゴ設定 |
| `UX > Localize` | `Settings > Views > Localization` | 保存（Save）やキャンセル（Cancel）、同期文言などの日本語化キー定義 |
| `UX > Options` | `Settings > Views > General` / `View type options` | `Starting view`・`Desktop mode` は `General`、FormやDetail等の既定オプションは `View type options` へ分割 |
| `Behavior > Actions` | `Actions` | 左ナビの第3項目として独立。全17種のアクション定義を管理する |
| `Behavior > Offline/Sync` | `Settings > Performance` / `Settings > Offline mode` | 高速化（`Delta sync` 等）は `Performance`、端末キャッシュ・オフライン画像保持は `Offline mode` へ分離 |
| `Behavior > Workflow` / `Reports` | `Automation` | Bot（Event → Process → Step → Task）へ一元化 |
| `Intelligence` | `Intelligence`（および `Automation` 内AIタスク） | 従来のOCR・予測モデルは `Intelligence` に残り、最新のGemini自動化タスクは `Automation` から呼び出す |
| `Security > Require Sign-In` ほか | `Security` | 左ナビ上の位置を維持（`Require Sign-In`／`Domain Authentication`／`Security Filters`／`Options`） |
| `Info > Properties` | `Settings > Information` | `Default app folder`・`App documentation`（仕様書出力）・アプリプロパティが入る |
| `Info > Spec` | `Settings > Data > Relationships` | テーブル間のリレーション相関図および設計一覧表の確認場所 |
| `Users`（左ナビタブ） | 上部ツールバー `Share` ダイアログ | 利用者招待とアクセス権付与は左ナビから消え、画面右上の `Share` ボタンへ移った |
| `Manage > Integrations` | `Settings > Integrations` | AppSheet API（`IN: from cloud services to your app`）や `Application Access Key` の発行画面 |
| `Manage > Author` | `Manage > Collaborate & Publish` | 共同編集（`Co-authors`）、オーナー移管（`Transfer`）、`Copy App`、`Delete App`、`Team Work` が入る |
| `Manage > Author > Editor Settings` | 右上プロフィールアイコン > `Editor settings` | アンドゥ回数などエディタ側の個人操作設定はアカウントメニューへ移された |
| `Manage > Deploy` / `Versions` / `Monitor` | `Manage > Deploy` / `Versions` / `Monitor` | `Manage` セクション配下の項目名はそのまま継続している |
| `INPUT("x", val)` | `[_INPUT].[x]` ＋ `Advanced > Inputs` | 式内の関数呼び出しを廃止し、アクション側の入力宣言とシステム変数参照へ分離 |

メニュー名はすべて原文表記を優先する。本書でも `Settings > Information`（設定＞情報）のように現行エディタの英語メニュー名をバッククォート付きで明記し、各節の初出時のみ括弧で日本語訳を補う方針を採った。エディタ自体が英語UI専用であり、ブラウザの自動翻訳をONにすると式エディタ内のキーワードやテーブル参照まで機械翻訳されて構文破損を起こすため、実務では画面そのままの英語ラベルで覚えるのが最も速く安全だからだ。

> **[実務メモ]** 過去の保守ドキュメントや社内Wikiで「UXタブを開く」と書かれていたら、`App` か `Settings > Views` のどちらかになる。画面そのもののレイアウト変更なら `App`、アプリ共通の動作設定や文字の日本語化なら `Settings > Views` か `Settings > Theme & brand` を確認すればよい。

---

## 巻頭-3：症状別・やりたいこと別「最速逆引きインデックス」

開発や運用保守の現場で「何が起きているのか見当もつかない」状態に陥る16の典型症状を並べた。目の前の現象に近い項目から原因の当たりを付け、右端の参照章へ直接進んでほしい。

| 現場の症状・やりたいこと | まず疑うべき原因・設定箇所 | 参照先 |
| :--- | :--- | :--- |
| 目的のViewの項目順を変えたいのに設定画面が見つからない | `System Generated` 内の自動生成Detail／Formの存在、`Column order: Manual`、またはSliceの列定義 | 第10章 |
| 共有ドライブにスプレッドシートを置いたのに添付ファイルがマイドライブに入る | 表データ参照先と `Default app folder` の分離仕様、および `Image/File folder path` 先頭 `/` の基準ズレ | 第9章 |
| Botの通知メールに対象Viewを埋めたい | `Embedded app view email`（Gmail限定）の設定要件と8つの制約、または `LINKTOROW()` リンク生成 | 第18章 |
| スプレッドシートの列順を変えたらアプリが壊れた | AppSheetスキーマとシート実列名のマッピング破壊、`_RowNumber` Key依存、`Regenerate schema` 未実施 | 第7章 |
| デフォルトのまま社内公開したら権限エラーが連鎖した | `Access mode: as app user` の誤選択や `Allow all signed-in users` 放置、シート直共有の混線 | 第20章 |
| 式の中に出てくる `[_THIS]` や `[_THISROW]` の意味がわからない | システム変数の評価コンテキスト（自分の列 vs 行コンテキスト vs ネスト親行 `[_THISROW-1]`） | 第13章 |
| アプリをコピーしたら別ファイルのマスタが合体しGASも止まった | `Copy App` 時の `Make a copy of the data` 初期ONによるシート複製統合とコンテナバインドGASのトリガー喪失 | 第5章・第22章 |
| `IMPORTRANGE` / `QUERY` のシートでメール列がKeyにできない | 数式再計算中の空行・ゴースト挙動および関数列Key不可仕様（`Read-Only` 直結かGAS静的スナップショットへ移行） | 第7章 |
| グループ化見出しだけ色を変えたいのにFormやDetailまで色が変わる | `Format Rules` の適用範囲仕様（`CONTEXT("ViewType")` による条件限定でVirtual Column増設を回避） | 第11章 |
| エラーでViewが消えて復旧できない | スキーマ不整合・不正な式・`Version History` 復元（無料Prototype状態の復元不可罠と3ステップ緊急復旧） | 第5章・付録A |
| `Manage > Monitor` の英語ログが読めない | 監視4画面の英語項目、`Audit History` JSON詳細、失敗Botログ、Performance Profileの待ち時間ボトルネック | 第21章 |
| 社内アプリが野良化・行方不明になっている／Googleサイトで管理したい | iframe埋め込みの技術制約（独自ドメイン不可・Cookie要件）、Good/Bad構成パターン、社内アプリ台帳の整備 | 第22章 |
| アプリオーナーを引き継ぎたい／退職前に何を移管すべきか知りたい | `Transfer` 手順、AppSheet DBの別移管漏れ、GAS再承認、マイドライブ残存ファイル、ライセンス伝染逆転 | 第22章 |
| Googleドライブのフォルダ参照アプリでサブフォルダを作ったら何も出なくなった | `Collection of files` データソースの非再帰仕様（階層構造非対応）と代替設計 | 第23章 |
| Table表示の列幅が狭すぎて毎回手動調整になる | `Wide` 設定と `Save & verify data` の文字数サンプリング仕様、先頭文字パディングやView設計による解消策 | 第23章 |
| GASとAppSheetを連動させたら `onEdit` が動かない／本番コードが壊れた | スクリプト経由更新での `onEdit` 不発、コンテナバインド禁忌、Headデプロイ直編集、`Return Value` 誤用 | 第19章 |

準備はこれで整った。次の第1章から、AppSheetの裏側で動いている3層アーキテクチャと作成者ライセンスの仕組みに踏み込む。
