# 第2部　現行エディタ全設定メニュー・全項目完全辞典

## 第4章　`Settings` メニュー全項目リファレンス（英日対訳・推奨設定・危険度付き）

現行AppSheetエディタの左ナビゲーション下部に配置された歯車アイコンの `Settings`（設定）メニューを開くと、アプリ全体の土台、外観、比較演算、画面既定値、同期性能、オフライン動作、外部API連携を制御する7つのサブカテゴリが並んでいる。旧エディタ時代に `Info`、`UX > Brand`、`UX > Options`、`UX > Localize`、`Behavior > Offline/Sync`、`Manage > Integrations` へ分散していた設定群が、現行UIではこの1箇所へ再編された。

既定値の意味を知らないまま運用へ入ると、稼働後に保存先の不整合やデータ比較バグが表面化する。本章で示す危険度ラベルも、現場トラブルの起きやすさと復旧コストを基準に次の3段階へ分けている。

| 危険度 | 判定基準 | 設定変更時の運用ルール |
| :--- | :--- | :--- |
| ★ | 表示や案内文のみに作用し、いつでも元の見た目へ戻せる項目 | 開発中に右側のライブプレビューを確認しながら適宜調整してよい |
| ★★ | 同期タイミング、画質、アクセス動線、端末保存、キャッシュ鮮度に直結する項目 | 本番利用者への影響範囲を整理し、テスト端末で検証してから反映する |
| ★★★ | ファイル保存先、空値評価ロジック、外部API権限を左右し、誤設定がリンク切れや情報漏洩に直結する項目 | 構築初期に仕様を固定する。稼働中アプリを変える場合はバックアップと全機能テストが必須 |

| 現行エディタメニュー | 節番号 | 主な管轄領域 | 旧エディタからの移行元 |
| :--- | :--- | :--- | :--- |
| `Settings > Information` | 4-1 | アプリ名・説明・既定フォルダ・公開メタ情報・仕様書HTML | `Info > Properties` / `Manage > App documentation` ほか |
| `Settings > Theme & brand` | 4-2 | 明暗テーマ・配色・ロゴ・起動画面画像・ヘッダー・フォント | `UX > Brand` |
| `Settings > Data` | 4-3 | テーブル関連図・式評価（空値比較モード） | `Info > Spec` / `Data > Tables` 周辺設定 |
| `Settings > Views` | 4-4 | 全般UX・画像圧縮・システムボタン・View種別既定値・日本語化 | `UX > Options` / `UX > Localize` |
| `Settings > Performance` | 4-5 | 起動時同期・遅延同期・自動更新・キャッシュ・差分同期 | `Behavior > Offline/Sync` |
| `Settings > Offline mode` | 4-6 | オフライン起動可否・画像およびPDFの端末事前保存 | `Behavior > Offline/Sync` |
| `Settings > Integrations` | 4-7 | AppSheet REST API・認証キー・外部連携サービス許可 | `Manage > Integrations` |

---

### 4-1　`Settings > Information`（設定＞情報）

`Settings > Information`（設定＞情報）を開くと、アプリの基本属性を定義する `App Properties`、利用者向け法務・案内リンクを載せる `Information for App Users`、開発引き継ぎ資料を残す `App Documentation` の3セクションが並ぶ。見た目は地味な入力欄の集合でも、Google共有ドライブ運用時のファイル迷子やChat連携時の文字切れを防ぐ起点がここに置かれている（旧 `Info > Properties` が移行し、旧 `Info > Spec` の機能は `Settings > Data` の `Relationships` へ移った）。

<!-- [図4-1] Settings > Information 画面全体と Default app folder による保存先分岐図 -->

| セクション | 項目名（英語） | 日本語訳・役割 | 実務推奨設定 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `App Properties` | `Short Name` | ホーム画面アイコン下やランチャーに出る短縮名（Chat appsは25文字上限） | 日本語10文字前後の業務名 | ★★ |
| `App Properties` | `Version` | 現在のアプリ定義バージョン番号（例：`1.000005`） | AppSheetの自動採番で管理される | ★ |
| `App Properties` | `Short description` | 一覧やChatカード用の短い1行概要（Chat appsは40文字上限） | 利用部門と目的を30文字以内で明記 | ★ |
| `App Properties` | `Category` | アプリ分類（旧UI由来の実質未利用フィールド） | 空欄または既定値のままにしてよい | ★ |
| `App Properties` | `Function` | 業務機能分類（Portfolioや管理一覧の整理ラベル） | 社内管理区分に合わせて選択 | ★ |
| `App Properties` | `Industry` | 業種区分（Template作成時などの分類情報） | 該当業種を選択（動作へ影響しない） | ★ |
| `App Properties` | `Description` | アプリ詳細説明文（Chat appsは200文字上限で切り詰め） | 用途と問い合わせ窓口を記載 | ★ |
| `App Properties` | `Personal use only?` | 個人利用専用アプリを示すフラグ | 業務アプリなら **OFF**（既定）を維持 | ★★ |
| `App Properties` | `Default app folder` | Bot生成ファイルや非Driveソース用の既定親フォルダ | 共有ドライブ基準の専用パスへ変更 | ★★★ |
| `Information for App Users` | `About Url` | メインメニュー `About` 画面からの遷移先紹介URL | 社内マニュアル（Googleサイト等）のURL | ★ |
| `Information for App Users` | `Use Public Owner` | 公開アプリ時に個人オーナーの代わりにチーム代表公開オーナーを表示（Enterprise Plus向け） | 組織の運用方針に従う | ★ |
| `Information for App Users` | `Privacy policy` | プライバシーポリシー文書・URL | 外部利用者向けアプリなら必須記載 | ★★ |
| `Information for App Users` | `Terms of use` | 利用規約文書・URL | 社内規定・利用規約ページを指定 | ★★ |
| `App Documentation` | `Purpose` | アプリの目的メモ（作成者向け記録） | 導入背景と対象業務を記録 | ★ |
| `App Documentation` | `Design Details` | テーブル構成や自動化方針の設計メモ（作成者向け記録） | 保守引き継ぎ担当向けの要点を記載 | ★ |
| `App Documentation` | `Readme PDF document` | 作成者限定で閲覧できる補足手順書・仕様PDF | 共有ドライブ上のPDFパスを指定 | ★ |
| `App Documentation` | `Reference Url` | 関連設計書やチケット管理画面への参照URL | 運用管理ドキュメントのURLを登録 | ★ |
| `App Documentation` | 仕様書ページリンク（最下部） | 全テーブル・列・式・View・Botを含む1枚のHTML仕様書を開く | 引き継ぎ・検査・手順書自動生成に出力 | ★ |

#### `Short Name` と `Description` の文字数境界

作成直後の `Short Name` には接続元スプレッドシートのファイル名がそのまま初期値として入るため、「顧客管理台帳_最新コピー2」のような仮名称の状態で現場へ配られるケースが多い。長い文字列を置いたままスマホのホーム画面へ追加するとアイコン下の名前が途中で切れて判別できなくなる。Google Chat連携（`Chat apps`）を展開する場合の制約はさらに厳格で、**`Short Name` が25文字、`Short description` が40文字、`Description` が200文字**を超えるとGoogle Chat側で超過分が無言で切り詰められる。短い識別名を `Short Name` に据え、正式案件名と問い合わせ窓口を `Short description` と `Description` へ振り分けておこう。

#### `Default app folder`（危険度★★★）：共有ドライブ運用での保存先分岐と誤解

新規アプリを作った直後の `Default app folder` 欄には作成者個人のマイドライブ配下を指す `/appsheet/data/<AppName-AccountId>` が自動でセットされる。これを個人ドライブのまま進めるとチーム運用で破綻を招く。

```mermaid
flowchart TD
    A[データ登録・ファイル生成が発生] --> B{発生元はどこか}
    B -->|FormでImage/File列に添付| C{元テーブルのデータソース}
    B -->|Automation BotのCreate a new file| D[Default app folder を基準に出力]
    C -->|Googleスプレッドシート| E{列設定 Image/File folder path に / 指定あり？}
    C -->|AppSheet Database / Cloud SQL| D
    E -->|いいえ（未指定・相対パス）| F[スプレッドシートと同階層のサブフォルダへ保存]
    E -->|はい（先頭スラッシュや絶対指定）| D
```

パス解決の仕組みを正しく切り分けたい。Form画面から `Image` 列や `File` 列へアップロードされたデータはテーブルのデータソースがGoogleスプレッドシートである限り、**そのスプレッドシートが置かれたフォルダと同じ場所のサブフォルダ**（既定は `<テーブル名>_Images/`）へ保存される。一方、`Default app folder` が基準点として機能する経路を挙げると、① Automation の `Create a new file` タスクが出力先フォルダを相対パスで指定したケース、② `AppSheet Database` や Cloud SQL のようにフォルダ階層を持たないデータソースの添付ファイル保存先、③ 列設定の `Image/File folder path` 先頭に `/` を付けたケースの3つに限られる（詳しい共有ドライブ設計とパス指定構文は第9章で解き明かす）。

> **[現場の罠]** スプレッドシート本体だけをGoogle Workspaceの「共有ドライブ」へ移管し、`Default app folder` をマイドライブ規定値のまま残す設計ミスは後を絶たない。写真の保存先だけが共有ドライブ内に作られるのに、Botが生成した請求書PDFだけはオーナー個人のマイドライブ `/appsheet/data/...` へ出力されるため、他社員が開けずに権限エラーで止まり、オーナーが退職してアカウント削除された日に過去の帳票が丸ごと消滅する。さらに、運用開始後から `Default app folder` を書き換えても過去ファイルが新フォルダへ自動移動するわけではなく、既存レコードが指す相対パスと実ファイルの所在が食い違って過去のPDFリンクが一斉に404で開けなくなる。構築初期の段階でデータソースと `Default app folder` の両方を共有ドライブ側の専用フォルダへ揃えておこう。

#### `App Documentation` 最下部の仕様書HTML出力

`App Documentation` セクションの一番下にあるリンクを開くと、全テーブル、全カラム型と計算式、Slice、View、Action、Botの定義を一枚へ展開したHTMLドキュメントが別タブで生成される。2024年5月のGoogleドライブ直リンク仕様変更の際に「アプリ定義内のどこかに `drive.google.com/uc` URLが残っていないかブラウザ検索で洗い出す」ための公式確認手順として案内されたほか、ブラウザの印刷機能でPDFへ出力すれば、付録Fで扱うPython＋ヘッドレスブラウザによる手順書自動生成パイプラインの入力ソースとしてそのまま使える。

---

### 4-2　`Settings > Theme & brand`（設定＞テーマとブランド）

`Settings > Theme & brand`（設定＞テーマとブランド）はアプリの明暗テーマ、基調色、ロゴ、起動画像、背景画像、ヘッダー表示、フォントを一括制御する（旧エディタ `UX > Brand` からの移行画面）。外観調整のメニューながら、複数アプリを並行運用する現場での取り違え防止に直結する設定が多い。

<!-- [図4-2] Settings > Theme & brand 設定パネルとスマホ・PC画面への反映対応図 -->

| セクション | 項目名（英語） | 日本語訳・役割 | 実務推奨設定 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Theme & Color` | `Theme` | ベース配色（`Light` / `Dark`）の切り替え | `Light`（屋外・明るい事務所向け）、`Dark`（暗所倉庫向け） | ★ |
| `Theme & Color` | `Primary color` | ボタン・強調要素・ヘッダーに使われる基調色 | 業務系統（稟議／点検／障害報告など）ごとに色分け | ★ |
| `Logos & Images` | `App logo` | アプリアイコン、ランチャー、ヘッダーに表示するロゴ | 識別性の高いカスタムPNG画像を明示指定 | ★★ |
| `Logos & Images` | `Launch image` | アプリ起動・初期同期中に表示するスプラッシュ画像 | **最小 600×600px 以上**の正方形・軽量画像 | ★ |
| `Logos & Images` | `Background image` | 全ページの背景画像 | **最小 1000×1000px 以上**（視認性優先で未指定を推奨） | ★ |
| `Header & Footer` | `Style` | ヘッダーの塗りスタイル（`Colored` 等） | `Colored`（アプリ識別しやすい） | ★ |
| `Header & Footer` | `Show view name in header` | 上部ヘッダーに現在のView名を表示 | **ON**（利用者の画面迷子防止） | ★ |
| `Header & Footer` | `Show logo in header` | ヘッダー左上に `App logo` を表示 | **ON**（別アプリ誤認防止） | ★ |
| `Header & Footer` | `Hide menu and search buttons` | 左上のメニュー（≡）と検索アイコンを隠す | 通常 **OFF**（キオスク単一画面専用時のみON） | ★★ |
| `Font` | `Font` | UI全体のフォント種類選択（カスタムフォント追加は非対応） | 標準・日本語OSと齟齬の少ない書体を選択 | ★ |
| `Font` | `Text size` | モバイル・タブレット上の基本文字サイズ指定 | 高齢作業員向けは拡大を検討（※PCブラウザ非反映） | ★ |

#### 見た目設定が業務ミスを減らす境界とブラウザ制約

`Primary color` と `Header & Footer > Style: Colored` を組み合わせて「稟議・承認は青」「設備点検は緑」「障害報告は赤」と業務系統ごとの色ルールを決め、さらに `Show logo in header` と `Show view name in header` をONにしておけば、画面を開いた瞬間に「いまどのアプリのどの画面を操作しているか」が一目でわかる。

逆に避けたい設定が2つある。第一に、`Background image` へ現場写真や濃い画像を敷く設定だ。一覧や詳細画面に文字が載る背景へさらに画像を敷くとコントラストが落ちて誤読が増え、同期時の読み込み負荷も重くなる（どうしても背景を使う場合も 1000×1000px 以上の薄い透かしに留め、`Launch image` も粗くならないよう 600×600px 以上を用意したい）。第二に、`Hide menu and search buttons` の無造作なONがある。ボタン遷移を完全に作り込んだ専用受付タブレット以外でメニューや検索バーを消すと、ユーザー自身が手動Syncや切り替え操作へ辿り着けなくなる。`Font` は独自フォントファイルのアップロードに対応しておらず、`Text size` の指定も**モバイルやタブレット表示には効くがPCデスクトップブラウザには反映されない**仕組みだ。PC側の拡大要望にはブラウザのズーム機能か第11章の `Format Rules` で対応する。

---

### 【コラム】初期アイコンの少なさが招く「別アプリの誤起動事故」と、Google Fonts PNG＋共有ドライブによるカスタムアイコン運用

AppSheetの標準ギャラリーで選べるアイコンは数十種類程度しかなく、抽象的な幾何学図形や似たシルエットに偏っている。同じ部署内で「出荷検品」「在庫棚卸」「備品申請」「施設予約」「設備点検」とアプリが増えると、複数の作成者が偶然同じ歯車やクリップボードのアイコンを選んでしまい、ランチャー画面や共有タブレットのホーム画面で**まったく別業務のアプリが同じ見た目のアイコンで横並びに並ぶ事態**が起きる。慌ただしい始業直後に隣のアイコンをタップし、よく似た入力Form画面へ気付きもせず別業務の実績を打ち込み続けてしまう――社内展開が進んだ現場で頻発する人為的データ汚染だ。

デザイン部門へ制作依頼を出す予算も時間もいらない。Google Fonts（Material Symbols & Icons）から用途別のPNG画像を書き出し、共有ドライブ内の共通UI資産フォルダへ置いて参照する運用が最も手堅い。

```text
1. Google Fonts Icons（https://fonts.google.com/icons）を開き、業務に直結する絵柄（トラック、工具、検品チェック、承認印など）を英語で検索する
2. 色をそのアプリの Primary color と揃え、視認性が落ちないサイズ（48dp以上・推奨200〜512px相当）のPNG形式でダウンロードする
3. 共有ドライブの共通UI資産フォルダ（例：共通UI資産/icons/）へ「点検_緑_工具.png」のように誰が見ても中身がわかる日本語ファイル名で保存する
4. AppSheet エディタの Settings > Theme & brand > App logo から、ファイルピッカーで共有ドライブ上のそのPNG実体（またはアプリフォルダ相対パス）を指定する
```

> **[実務メモ]** 2024年5月以降、`drive.google.com/uc` 形式のGoogleドライブ直リンクURL指定は非対応になった。手順4では公開URL文字列を貼り付けず、必ずAppSheetのファイルピッカーから共有ドライブ内のPNG実体を選択するか相対パスで紐付けよう。さらに別の社員の端末だけ画像が割れて表示されない現象が起きた場合、原因の大半はアイコン置き場フォルダの閲覧権限不足か、OS側のホーム画面ショートカットキャッシュにある。利用者グループへの閲覧権限付与と、アイコン更新後のショートカット再作成をセットで案内しておきたい（権限設計や `Secure image access` との衝突回避、組織でのUI標準化手法は第9章・第20章・第22章で解説する）。

---

### 4-3　`Settings > Data`（設定＞データ）

`Settings > Data`（設定＞データ）を開くと、テーブル構造の繋がりを可視化する `Relationships` と式エンジンの空値評価仕様を決める `Expressions` の2領域を管理できる。設定数自体は2項目と少ないものの、後者の選択ミスが一覧フィルタの欠落やBot誤作動へ直結する。

<!-- [図4-3] Settings > Data（Relationships Graph View と Blank value comparison mode 設定画面） -->

| セクション | 項目名（英語） | 日本語訳・役割 | 実務推奨設定 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Relationships` | `List view` / `Graph view` | `Ref` で結ばれた全テーブルの関連図・設計一覧（旧 `Info > Spec` 由来） | 設計確認・テーブル削除時の影響監査で参照 | ★ |
| `Expressions` | `Blank value comparison mode` | `=` や `<>` で空値（Blank）を比較する際の解釈モード（`Legacy` / `Consistent`） | 新規は **`Consistent`** 固定。既存も検証後に移行 | ★★★ |

#### `Relationships`（List View と Graph View）

`Relationships` を開くと、全テーブル構造をリスト形式で追える `List view` と、`Ref` 参照を矢印で結んだER図風の `Graph view` を切り替えられる。テーブル数が増えたタイミングでどのマスタがどの明細テーブルから参照されているかを俯瞰し、矢印が繋がっていないテスト残骸シートの整理や、親子間で矢印がループする双方向参照の修正（第6章・第7章の正規化基準）に役立てる。

#### `Blank value comparison mode`（危険度★★★）：`Legacy` 放置の2大破壊パターン

テンプレートから複製したアプリや過去に作られた既存アプリを開くと、後方互換のために `Blank value comparison mode` が `Legacy` のまま残っている例が少なくない。放置すると実務上2つの不可解なバグを踏む。

第一のバグとして挙げられるのが**クライアント端末とAppSheetサーバーでの判定食い違い**だ。`Legacy` 設定下のモバイルアプリ上ではクライアント側の式評価が数値列等の空欄をゆるく `0` 相当とみなして `[未入力金額] = 0` を `TRUE` と返す場面がある一方、同期時のサーバー評価やCSVエクスポートの検索評価は厳格に非一致として扱う。その結果、画面上の絞り込み件数とCSV出力件数・Bot判定結果が食い違う現象が発生する。

第二のバグとして一層危険なのが**テキスト比較での空文字ワイルドカード暴走**である。`Legacy` の `=` 演算子はテキスト型に対して前方一致に近い挙動をとる場面があり、`TOP(空になったSlice[Key], 1)` が偶然空文字 `""` を返した瞬間、`[Key] = ""` が「全文字列が空文字で始まる」と解釈されて**テーブル全行に一致し、通知Botが全顧客へ一斉誤爆する**事故まで起こり得る。

`Consistent` モードへ切り替えればクライアント・サーバー双方で厳密な空値比較ルールが適用され、こうした食い違いと全件マッチを防げる。新規作成アプリでは最初から `Consistent` を選んでおこう。ただし長年 `Legacy` で動かした既存アプリを途中から切り替える場合、それまで空欄でも曖昧に通っていた `Show_If`、`Valid_If`、Slice条件、Bot発火条件が一斉に `FALSE` 側へ倒れて動かなくなる副作用が出るため、事前にアプリコピー上で `=` / `<>` による空文字比較を `ISBLANK()` や `ISNOTBLANK()` へ洗い替え、全画面・全Botの動作テストを通してからリリースする手順を踏む（設定自体はいつでも `Legacy` へ戻せる。演算子の詳しい挙動は第12章および第24章で詳解する）。

---

### 4-4　`Settings > Views`（設定＞ビュー）の3セクション完全解説

旧エディタの `UX > Options` と `UX > Localize` に収められていた表示・入力・文言設定が、現行エディタでは `Settings > Views` 配下の **`General`**、**`View type options`**、**`Localization`** の3パネルへ整理された。個別View側で上書きできる設定と、アプリ全体へ一律固定されて個別上書きできない設定が混在する点に注意したい。

#### 4-4-1　`General`（全般設定）

`General` パネルは `Data Formats`、`General`、`Inputs`、`System Buttons` の4ブロックで構成される。とりわけ `Inputs` と `System Buttons` の多くはアプリ全体へ強制適用され、個別View側から変更できない。

<!-- [図4-4] Settings > Views > General（Data Formats / General / Inputs / System Buttons）設定一覧 -->

| セクション | 項目名（英語） | 日本語訳・役割 | 実務推奨設定 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Data Formats` | `Use accounting format` | `Price` 列を会計記号付き・桁揃え形式で表示する | 日本円の業務表は視認性次第で任意（既定OFF） | ★ |
| `General` | `Starting view` | アプリ起動直後に開く初期Viewを指定（式による分岐指定可） | ロールや主業務の起点Viewを指定 | ★ |
| `General` | `Start with About` | インストール初回起動時のみ本体画面の前に `About` 説明画面を出す | 通常 **OFF**（規約同意が必須の現場のみON） | ★ |
| `General` | `Show name and email in the side menu` | サイドメニュー内にログイン中ユーザーの氏名・メールを表示 | 共有端末での誤ログイン防止に **ON** | ★ |
| `General` | `Pull to refresh` | 画面を下方向へ引っ張って手動同期を開始する操作を許可 | スマホ運用では **ON** | ★ |
| `General` | `Preview new features` | AppSheet のプレビュー段階新機能を試験適用する | **本番アプリは OFF 固定**（検証コピーのみON） | ★★ |
| `General` | `Desktop mode` | PCブラウザ向けのマルチペイン新デスクトップUIを有効化 | 新規アプリ **ON**（既存移行はレイアウト崩れ検証要） | ★★ |
| `Inputs` | `Image upload size` | アップロード画像の自動縮小上限（5段階・**個別上書き不可**） | 通常業務 **`Default`（600px）**／精密記録 **`Medium`（800px）** | ★★★ |
| `Inputs` | `Save images to gallery` | モバイル端末撮影画像を端末のカメラロールにも保存するか | 機密保護・BYOD運用は **OFF**（Android 15.7+ / iOS 15.2+） | ★★★ |
| `Inputs` | `Allow image input from gallery` | 端末アルバム内の既存画像選択を許可（OFFでカメラ撮影強制・**上書き不可**） | 改ざん抑止・当日撮影証拠の強制は **OFF** | ★★ |
| `Inputs` | `Allow scan input override` | バーコード・NFCスキャン値の手入力修正を許可（**上書き不可**） | 棚卸や実績改ざんの抑止なら **OFF** | ★★ |
| `System Buttons` | `Allow five views in the bottom navigation bar` | 下部ナビ最大5件化＋同期を上部ヘッダー・共有をサイドメニューへ移動 | 下部タブを4〜5個配置したいスマホアプリで **ON** | ★ |
| `System Buttons` | `Disable share button` | 他の利用者へインストールリンク等を共有するボタンを無効化 | **ON**（社内統制アプリは無断拡散防止） | ★★ |
| `System Buttons` | `Allow users to provide feedback` | ログイン済みユーザーからのフィードバック送信を許可 | 社内サポート窓口を別経路で持つなら OFF | ★ |

`Starting view` は固定のView名だけでなく右端のフラスコアイコンから式を書ける。たとえば `IF(USERROLE() = "Admin", "管理者承認一覧", "マイ申請一覧")` と記述すれば、同じアプリURLを開いた際にも管理職と一般申請者で初期画面を自動的に振り分けられる。

現場トラブルが集中する箇所が **`Inputs`** の画像系設定だ。まず **`Image upload size`** の正確な長辺ピクセル上限は次の通り **`Low`（200px）、`Default`（600px）、`Medium`（800px）、`High`（1,600px）、`Full`（縮小なしの原寸）** の5段階となる。`Full` を選択すると最新スマートフォン写真（1枚5〜10MB）がそのままドライブへ蓄積し、ストレージ逼迫とオフライン・サムネイル表示の遅延を引き起こす。通常の書類や現場写真なら `Default`（600px）か `Medium`（800px）で十分な判読性を保てるし、小さな型番の拡大確認が必要な点検業務でも `High`（1,600px）を上限の目安に置けば破綻しにくい（この設定はアプリ全体固定のため、超高精細写真だけ分けたい場合はアプリ自体を分離する）。

個人情報や顧客設備を撮る現場で見落とされやすいのが **`Save images to gallery`** である。ONのまま運用すると撮影した写真がGoogleドライブへ上がるだけでなく**従業員のスマートフォン写真アプリ（カメラロール）にもフル解像度で自動保存**される。これをOFFにすれば**モバイルアプリ Android 15.7 以降・iOS 15.2 以降**の環境ではカメラロールへ保存されず、アプリ外から写真を取り出せなくなる（それ以前の旧アプリバージョンでは端末仕様により常にカメラロールへ保存される点に注意）。私物端末（BYOD）を認める業務ではOFFを基本としつつ、極めて稀に画像バイナリを伴わない異常同期が起きた際にカメラロール側の複製をバックアップとして救出できなくなるトレードオフだけ理解しておきたい。あわせて **`Allow image input from gallery`** をOFFにすればアルバム内の過去写真の使い回しを封じて「いま現場でカメラ起動した写真」のみを通せ、**`Allow scan input override`** のOFFと組み合わせればバーコード読み取り値の手修正も遮断できる。

`Desktop mode` の切り替えも判断を誤りやすい。新規作成アプリでは既定ONになっており、PCブラウザの大画面で一覧と詳細・入力Formを並べるマルチペインUIで動作する。ただし旧来のモバイル基準ダッシュボードや画面幅ハックで作り込んだ既存アプリを途中からONへ変更すると、カード余白やインライン表が崩れやすいため、必ずコピー環境でPC・タブレット・スマホの3サイズを確認してから切り替えるべきだ。`System Buttons` の **`Disable share button`** も社内展開で忘れずONにしておきたい防御スイッチになる。標準のままだと利用者がサイドメニューの `Share` からインストール案内メールを任意の宛先へ送れてしまうほか、`Detail` View表示中に押した場合はそのレコードの詳細情報が共有文面へ展開される仕様になっている。部外者への不用意な情報・URL流出を防ぐためにも、`Disable share button` をONにして無効化しておく運用が安全だ。

#### 4-4-2　`View type options`（ビュー種別ごとの共通既定値）

`View type options` では `Dashboard view`、`Detail view`、`Form view`、`Map view`、`Table view` の5種別についてアプリ全体で効く共通既定値を設定する。ここで混乱しやすい境界として、**現行エディタの `View type options` 配下には `Chart` 専用の共通設定やカラム個別の `Input mode` 設定は含まれていない**。`Chart` の見た目や配色は各 `Chart` View 側、入力UI方式は第6章の各 `Column` プロパティ側で設定する構造になっている。

| 対象View種別 | 公式項目名（英語） | 日本語訳・公式仕様 | 上書き可否・実務ポイント | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Dashboard view` | `Show overlay actions in dashboards` | ダッシュボード内の全View上にオーバーレイActionを表示 | ONにすると各View内の `+` 追加等が即押しできる | ★ |
| `Detail view` | `Detail style` | 詳細画面の既定スタイル（`Normal` / `Centered` / `No Headings` / `Side-by-side`） | 個別 `Detail` Viewで上書き可。項目数多めなら `Side-by-side` | ★ |
| `Detail view` | `Detail image style` | 詳細画面の画像表示形式（`Fill` / `Fit` / `Background`） | 個別 `Detail` Viewで上書き可。**図面や書類切れ防止は `Fit`** | ★ |
| `Detail view` | `Include Show columns in detail views` | 既定ではFormのみに表示される **`Show` 型列をDetail画面にも描画** | 個別Viewで上書き可。**注記や見出し枠を出すなら ON** | ★★ |
| `Detail view` | `Nested row display` | 関連参照リスト（インライン子一覧）に展開操作なしで表示する最大行数 | 個別 `Detail` View側（`Max. nested rows`）で上書き可 | ★ |
| `Form view` | `Form page style` | 複数ページFormの既定スタイル（`Default` / `Page Count` / `Tabs`） | 個別 `Form` Viewで上書き可 | ★ |
| `Form view` | `Form style` | 入力ラベルと枠の配置（`Default` / `Side-by-side`） | 個別 `Form` Viewで上書き可。PC重視なら `Side-by-side` | ★ |
| `Form view` | `Hide from numbering` | Form内のフィールド番号表示を隠す | 通常ON（項目番号は現場で誤解を招きやすいため） | ★ |
| `Form view` | `Advanced forms automatically` | 項目入力完了後に自動で次の項目・次ページへ送る | 連続スキャン検品では効率重視で **ON**、慎重入力ではOFF | ★ |
| `Form view` | `Apply show-if constraints universally` | **`Show_If` 列制約をFormだけでなくアプリ全体へ適用** | **上書き不可**。一覧や詳細でも条件列を隠せるため **ON推奨** | ★★ |
| `Map view` | `Use my Google Maps integration` | ジオコーディングにアカウント設定のGoogle Mapsキーを使用 | **月間1,000件超の住所ジオコーディング時はON必須** | ★★ |
| `Map view` | `Max pin limit` | Map Viewに表示するピンの最大数上限 | 大量データ描画による端末固まり対策として調整 | ★ |
| `Map view` | `Hide points of interest` | 地図上の周辺店舗・施設アイコンを非表示にする | 顧客ピンを背景店舗と区別したい配送・巡回用途で **ON** | ★ |
| `Table view` | `Show column headers` | Table View上部に列見出しを表示（**上書き不可**） | 業務一覧では識別のために **ON** が基本 | ★ |
| `Table view` | `Keep original column order` | AppSheetの自動列並び替えを無効化し設定順を維持（**上書き不可**） | **ON** 推奨（画面幅による勝手な列順変化を防ぐ） | ★ |
| `Table view` | `Right-align numeric columns` | 数値型列を右揃え表示（**上書き不可**） | 金額・数量比較の見やすさ向上に **ON** | ★ |
| `Table view` | `Disable user sorting` | 列ヘッダークリックでのユーザー自由ソートを禁止（**上書き不可**） | 工程順など閲覧順を固定したいアプリのみON | ★ |

実務で差がつく2つのスイッチを押さえておこう。1つ目が **`Detail view > Include Show columns in detail views`** だ。初期値のOFF設定だと、見出し・区切り線・案内文を作る `Show` 型カラムが入力用のForm画面にしか現れず、保存後の詳細画面を開いた瞬間にすべて消える。第10章で解説する「入力・詳細画面にグレーアウトしない読み取り専用テキストを差し込む手法」を成立させるためにも、このスイッチをONにしておきたい（図面写真等の欠けを防ぐ `Detail image style: Fit` もセットで確認する）。

2つ目が **`Form view > Apply show-if constraints universally`** である。これをONにすれば `Show_If` の表示条件がForm以外のTable・Detail画面でも効くようになり、「ステータスが完了のときだけ完了日列を見せる」といった自然な画面設計が通る。逆にOFFのままだと一覧や詳細画面には `Show_If` で隠したつもりの内部フラグ列まで丸見えになりやすい（ただしアプリ全体固定・個別上書き不可のため、途中ON時は全Table画面に意図しない列非表示が起きないか点検する）。`Table view` の4項目もすべてアプリ全体適用であり、特に `Keep original column order` がOFFだと画面幅に応じてAppSheetが列順を勝手に再配列してしまうため、業務一覧の視認性を保つならONへ固定しておこう。

#### 4-4-3　`Localization`（ローカライズ・日本語化）

システムが標準出力する英語ボタンや確認メッセージ（`Save`、`Cancel`、`Add`、`Search`、`Sync` 等）を日本語へ置き換える設定画面だ。現場へ配布する前に日本語訳を入れておくだけで誤操作や質問が減る。代表的な置換キーは次の通りで、全キーの一覧定義は付録Bへまとめている。

| システムキー（英語） | 既定の英語表示 | 実務推奨の日本語訳（例） | 設計上の注意 |
| :--- | :--- | :--- | :--- |
| `Save` | `Save` | `保存` / `登録する` | 申請業務なら `申請を確定` など業務動詞にすると誤押下が減る |
| `Cancel` | `Cancel` | `キャンセル` / `戻る` | Form破棄の誤タップを防ぐなら `入力を破棄` も有効 |
| `Add` | `Add` | `新規登録` | 長すぎると下部やインライン表示で省略されるため4文字以内 |
| `Edit` | `Edit` | `編集` | 状態に応じて式で文言を切り替えられる |
| `Delete` | `Delete` | `削除` | `Are you sure?` 系確認文言と合わせて破壊操作を明示 |
| `Search` | `Search` | `検索` | 画面上部検索バーのプレースホルダー文言として表示 |
| `Sync` | `Sync` | `同期` / `最新化` | 高齢スタッフが多い現場ほど `最新データ取得` が伝わりやすい |
| `Syncing` | `Syncing` | `同期中...` | 処理待機中であることを視覚的に伝える |
| `Yes` / `No` | `Yes` / `No` | `はい` / `いいえ` | `Yes/No` 型ボタン表記に直結するため質問文と揃える |
| `New` / `View` / `Clear` | `New` / `View` / `Clear` | `新規作成` / `詳細` / `クリア` | ドロップダウン選択肢や一覧リンクに露出する |
| `No items` | `No items` | `該当データがありません` | 表示件数0件時の空状態文言 |

各キー右端のフラスコアイコンを押せば固定文字列ではなく式を記述できる。海外拠点や技能実習生とアプリを共用したいケースなら、`IF(USERLOCALE() = "ja-JP", "保存", "Save")` のような端末ロケール判定や、`USERSETTINGS("言語")` を使った次のような `SWITCH()` 式で動的に文言を切り替えられる。

```excel
SWITCH(
  USERSETTINGS("言語"),
  "English", "Submit Report",
  "Tiếng Việt", "Gửi báo cáo",
  "報告書を提出"
)
```

> **[補足]** `Localization` の式は画面上のシステムボタンやダイアログを描画するたびに評価される。ここに何千行ものシートを走査する `SELECT()` や重い `LOOKUP()` を書くと画面遷移のたびに描画が重くなるため、動的切替は `USERSETTINGS()`、`USERLOCALE()`、`USEREMAIL()` 判定といった軽量な式だけに限定しておこう。

---

### 4-5　`Settings > Performance`（設定＞パフォーマンス）

`Settings > Performance`（設定＞パフォーマンス）は端末とクラウド間の同期タイミング（`Sync: App to Cloud`）、およびクラウドとデータソース間のキャッシュ・差分取得（`Sync: Cloud to Data Source`、**Coreプラン以上対象**）を制御する画面だ（旧エディタ `Behavior > Offline/Sync` から同期関連設定が独立）。裏側の動作仕様を知らずに高速化トグルをすべてONにすると、未送信画像の蒸発や古いキャッシュの引き当てによる二重受注を引き起こす。

<!-- [図4-5] Settings > Performance 設定項目と同期オプション選択フロー図 -->

| セクション | 項目名（英語） | 日本語訳・公式動作仕様 | プラン制約・推奨方針 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Sync: App to Cloud` | `Sync on start` | アプリ起動のたびに強制同期し、完了まで画面操作をブロックする | 古いキャッシュ作業を防ぐ業務で **ON** | ★★ |
| `Sync: App to Cloud` | `Delayed sync` | 編集・追加・削除のたびには同期せず、端末キューに積んで待ち時間を省く | 単体ON＋`Automatic updates` OFFでは裏送信されない。**ブラウザ撮影厳禁** | ★★★ |
| `Sync: App to Cloud` | `Automatic updates` | アプリ起動時、キュー追加時、前回同期から30分経過時にバックグラウンド自動同期 | オンライン通常業務は `Delayed sync` とセットで **ON** | ★★ |
| `Sync: Cloud to Data Source` | `Server caching` | クラウド側メモリへテーブルデータを**最大5分間**キャッシュ（Core以上） | **`Read-Only` テーブルのみ対象**。巨大な静的マスタのみ検討 | ★★★ |
| `Sync: Cloud to Data Source` | `Delta sync` | 前回取得時点から変更があったテーブルのみ再取得して転送量を削減（Core以上） | **Google Sheets / AppSheet DB のみ有効**（Security Filter時や数式多用シートは注意） | ★★★ |
| `Sync: Cloud to Data Source` | `Quick sync` | 同一アプリ版の他ユーザーによる保存変更を短時間で画面へ反映（Core以上） | 併用要件あり。排他制御の代替にはならない | ★★ |

```mermaid
flowchart TD
    A[同期方式の選定開始] --> B{Webブラウザで画像撮影やファイル添付を行うか}
    B -->|はい| C[Delayed sync は必ず OFF に固定]
    B -->|いいえ（ネイティブ端末または文字入力中心）| D{入力連打時の待ち時間0秒が最優先か}
    D -->|はい| E[Delayed sync ON ＋ Automatic updates ON]
    D -->|いいえ（入力直後に結果反映必須）| F[Delayed sync OFF ＋ Sync on start ON]
    C --> G{巨大なRead-Only静的マスタに限定して高速化したいか}
    E --> G
    F --> G
    G -->|はい・最大5分遅延を許容| H[Server caching ON（Core以上）]
    G -->|いいえ・リアルタイム反映必須| I[Server caching OFF]
```

#### `Delayed sync` と `Automatic updates` の組み合わせ・ブラウザ撮影禁止境界

保存のたびに10秒前後の同期待ちが出るのを嫌い、`Delayed sync` だけをONにして `Automatic updates` をOFFのまま展開する設定が現場で最も多い誤用である。この構成では変更データが端末ローカルのキューに溜まり続け、利用者が手動でSyncボタンを押さない限りスプレッドシートへ一切送信されない。午前中に登録した点検結果が夕方まで事務所側のPCに届かず、そのまま端末故障が起きれば当日の記録が消えてしまう。待ち時間を隠しつつ裏で自動送信したい通常の社内オンライン業務なら、**`Delayed sync` と `Automatic updates` の両方をON**にする組み合わせを選ぼう（ただしオフラインからオンラインへ復帰した直後だけは即時送信されず次回30分以内の同期サイクルまで待つケースがあるため、急ぎの際は手動Syncを押す運用を添える）。

絶対に外してはならない例外が**Webブラウザ上でカメラ撮影や画像アップロードを行うアプリ**だ。公式ドキュメントでも「ブラウザ実行＋画像取得アプリでは `Delayed sync` を有効にするな」と明記されている。未送信画像をキューへ抱えたままブラウザタブを閉じる（またはスマホブラウザで別アプリへ切り替えてOSにメモリ回収される）と、ブラウザ内に保持されていた画像バイナリが復元不能な形で消滅するためだ。画像証拠を扱うWebブラウザ利用アプリを使うケースなら、保存完了まで確実に待つ `Delayed sync` OFF構成の一択になる。

#### `Server caching`・`Delta sync`・`Quick sync` の無効化条件と鮮度劣化

**`Server caching`（Coreプラン以上）** は更新頻度の低いテーブルを読み込む際の速度を稼ぐ機構だが、2つの厳格な制約を負う。第一に、変更を許したテーブル（Adds / Updates / Deletes 許可）には一切効かず、**`Read-Only` 設定のテーブルのみ**に適用される。第二に、AppSheetサーバー上のキャッシュ保持時間は**最大5分間**だ。誰かがスプレッドシート側で単価マスタを直接書き換えて「いますぐ見直して」と連絡しても、最大5分間は手動Syncを何度押しても古いキャッシュデータが端末へ降りてくるため、在庫引き当てや承認系テーブルで使ってはならない。

**`Delta sync`（Coreプラン以上）** の適用対象は **`Google Sheets` と `AppSheet Database` に限定**され、Googleドライブ側の `LastModifiedTime` 等を参照して変更のないテーブルの再取得をスキップする。ここで実務上の罠が2つ重なりやすい。まず **`Security Filter` を設定したテーブルでは `Delta sync` 設定自体が完全に無視**されてフル同期へ戻る。さらにシート内に `IMPORTRANGE()`、`QUERY()`、`NOW()`、`TODAY()`、あるいは別GASが自動書き換えする動的セルが含まれる場合、シートの最終更新判定に引っかからずAppSheetサーバーが「変更なし」と誤認するため、最新の数値へ切り替わらず `Virtual Column` も再計算されないまま古い値が居座り続ける。数式シートを扱うアプリで「更新が画面に出ない」症状に直面したら、真っ先に `Delta sync` をOFFに戻して切り分けたい。

**`Quick sync`（Coreプラン以上）** は同じアプリバージョンの他ユーザーが保存した変更を待たずに画面へ反映させる補助機能だが、`Sync on start` と `Automatic updates` の併用が推奨され、高度な `Security Filter`・シート側数式・全件同期を前提とする `Virtual Column` を持つ構成では制限がかかる。個別の更新差分がサーバーキャッシュを一時経由するため、データ所在地（Residency）要件の厳しい組織ではOFFにしておく必要がある（第21章でパフォーマンストレードオフを整理する）。

---

### 4-6　`Settings > Offline mode`（設定＞オフラインモード）

`Settings > Offline mode`（設定＞オフラインモード）は旧エディタ `Behavior > Offline/Sync` から切り出された2項目だけを持ち、地下ピット、山間部のトンネル工事、厚いコンクリートの冷凍倉庫内など電波が届かない現場で作業を止めないための専用パネルだ。

<!-- [図4-6] Settings > Offline mode の2項目と事前キャッシュ・後勝ち競合の仕組み -->

| セクション | 項目名（英語） | 日本語訳・役割 | 実務推奨設定 | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `Offline Use` | `The app can start when offline` | 圏外の状態でもホーム画面アイコンからアプリを起動できるようにする | 圏外作業が存在するモバイルアプリのみ ON | ★★ |
| `Offline Use` | `Store content for offline use` | テーブルが参照する画像・PDFをオンライン時に端末へ事前キャッシュする | 圏外で図面やマニュアルを開く用途のみ ON | ★★★ |

#### オフライン機能が成立する4つの絶対条件とブラウザ制限

2つのスイッチをONにしただけで圏外現場の運用が自動成立するわけではない。実務で詰まらないための前提と物理制約を4点に整理する。

第一に、**「一度はオンライン状態でアプリを開いて初回同期を完了させておくこと」**と、ショートカット再作成のルールだ。すでに利用者のスマホホーム画面へアプリのショートカットを追加したあとから `The app can start when offline` をONへ変えても、既存ショートカットには反映されない。必ず既存ショートカットを一度削除し、再インストールしてから事前同期を完了させた状態で圏外へ持ち出す必要がある。

第二に、**Webブラウザ実行時の仕様境界**がある。公式ドキュメントのとおり、Webブラウザ上でアプリを事前に開いたままオンライン読込を済ませておけば、タブを閉じずアンロードもされない範囲でテキストデータのオフライン入力自体は続けられる。ただし**完全圏外でのブラウザ新規起動と `Store content for offline use` による画像・PDFの事前キャッシュはブラウザでは一切機能しない**。フォームで撮った画像・文書もブラウザタブを閉じる前に必ずオンラインで同期し切る必要がある。

第三に、**相対パス要件とバックグラウンド非同期ダウンロードの待機時間**だ。`Store content for offline use` がキャッシュ対象にできるのは公式仕様準拠の相対パス（スプレッドシートや `Default app folder` 基準）で指定されたファイルのみであり、`https://...` の外部URLは端末へ保存されない。しかも初回同期が終わって一覧画面が開いた瞬間には画像・PDFはまだ落ちておらず、裏側の非同期通信で数分かけて端末へコピーされる。現地へ出発する前にオフィスで数分間待機し、機内モードへ切り替えて実際に図面PDFが開けるかテストしておきたい。

第四の注意点が**端末ストレージ枯渇と同時編集の後勝ち上書き**だ。数千枚の過去写真が入ったテーブルを無差別に事前キャッシュすると安価な現場端末の容量を食い潰すため、第5章・第6章・第20章で扱う `Security Filter` による直近案件への絞り込みを外せない。さらに圏外にいた2人の作業員が同じ設備行を別々に更新して帰社後に同期した場合、AppSheetは行単位の自動マージを行わず**後から同期した方のレコードで先の変更を上書き（Last Write Wins、第23章参照）**する。複数人が圏外で同じ対象へ書き込む業務なら、既存行の上書きではなく「点検履歴テーブルへの新規行追記型（Add-Only）」へデータ設計を寄せておこう。

---

### 4-7　`Settings > Integrations`（設定＞統合）

`Settings > Integrations`（設定＞統合）では外部システムからAppSheetアプリをREST API経由で操作する受信ゲート（`IN: from cloud services to your app`）と、Firebase・地図ジオコーディング・バーコードスキャナなどの外部連携機能群（`External Services`）を管理する（旧エディタ `Manage > Integrations` からの移行画面）。

<!-- [図4-7] Settings > Integrations（AppSheet API キー発行と External Services 設定） -->

| セクション | 項目名（英語） | 日本語訳・役割 | 必要プラン・実務ポイント | 危険度 |
| :--- | :--- | :--- | :--- | :--- |
| `IN: from cloud services to your app` | `Enable` | AppSheet REST API による外部からのCRUD・Action起動を許可 | **Enterprise / Enterprise Plus 限定**。未利用時は OFF | ★★★ |
| `IN: from cloud services to your app` | `Application Access Key` | API呼出時にHTTPヘッダへ付ける認証キーを発行・無効化・削除 | 接続元システムごとに別キーを発行し定期ローテーション | ★★★ |
| `External Services` | `Allow Firebase` | Firebase連携・ブランドアプリのプッシュ通知利用を許可 | Core以上（※OFF時はブランドアプリまたはブラウザ専用） | ★★ |
| `External Services` | `Allow maps and geocoding` | Google Maps描画および住所の緯度経度変換（ジオコーディング）を許可 | Core以上（大量利用時はAccount設定のキー連動が必須） | ★★ |
| `External Services` | `Allow barcode/QRcode scanning` | カメラや外部スキャナによるバーコード／QR読取機能を許可 | Core以上。検品・在庫・資産管理で ON | ★ |
| `External Services` | `Barcode/QRcode scanning service` | 利用するスキャナエンジン（標準搭載 / Scandit等）の選択 | Core以上（Scandit利用時は別途ライセンス登録要） | ★ |

> **[補足]** 現行エディタの公式ヘルプ上でも案内されているとおり、`External Services` 配下の設定項目を確認・編集する際、画面構成の都合で右上から一時的に旧エディタ（Legacy Editor）へ切り替えて設定するよう求められる場合がある。現行UI側で該当項目が見当たらないときは旧エディタの `Manage > Integrations > External Services` を確認しよう。

#### AppSheet API（`IN: from cloud services to your app`）の権限重みとキー保護

外部のGoogle Apps Script、Looker連携、Zapier、あるいはAppSheet自身のBot WebhookからAppSheetアプリへHTTP POSTリクエストを送り、テーブル行の追加（Add）、更新（Edit）、削除（Delete）、行検索（Find）、登録済みActionの強制実行まで叩きたい場合に開く入口が `IN: from cloud services to your app` である。まず **`Enable`** をONにし、続けて **`Create Application Access Key`** から秘密キーを発行して使うが、この機能自体は **Enterprise プラン（Enterprise Plus）専用** であり、Coreプラン以下の契約ではエラーで弾かれる。

発行された `Application Access Key` を使えば、文字どおりアプリ作成者と同等の権限で全テーブルを読み書きできる。利用者のログイン画面を通さずにサーバー間通信でデータを直接書き換えられる反面、このキー文字列と App ID の2点が漏洩すれば誰でもアプリ内の機密テーブルを操作できる状態に陥る。実装に際して、①ブラウザで動くクライアントJavaScriptやGitHubの公開リポジトリへ絶対に直書きせず、GASの `PropertiesService.getScriptProperties()` やサーバー側シークレット管理へ隔離すること、②連携元システムごとに別のキーを発行して用途名をメモし、流出疑い時に当該キーだけを即座に無効化できるよう分離すること、の2点を徹底しよう（具体的なJSONペイロードの組み方とGASからの呼び出しパターンは第19章の `19-1` および `19-5` で詳解する）。

ここまでで `Settings` メニュー全7画面の制御境界とリスク項目が出揃った。続く第5章では `Security`・`Manage`・`My account` の各設定へ進み、サインイン認証、行単位のアクセス遮断、公開・復元時の実務トラブルを順に解剖していく。
