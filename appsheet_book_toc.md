# 『AppSheet 最新完全リファレンス＆実務設計辞典（仮）』完全目次

- **対象読者**：入門チュートリアルを終えた後に実務導入・社内展開の壁にぶつかっている開発者、情シス・DX推進担当者、チーム運用管理者
- **基準環境**：現行AppSheet新エディタ（New Editor）／新デスクトップUI（Desktop mode）／AppSheet Database／`[_INPUT]` 構文／Gemini in AppSheet
- **構成方針**：1本のサンプルアプリを作って終わる入門書の型を捨て、メニュー・用語・関数・設計・運用事故・禁忌をすべて逆引き・網羅できる「辞典＋実務防衛マニュアル」として編纂する（想定550〜650ページ級）。

---

## 巻頭特集：古い情報に振り回されないための準備ガイド

- **巻頭-1** なぜ従来の入門書やYouTube動画どおりに操作できないのか（新エディタへの再編と廃止仕様一覧）
- **巻頭-2** 旧エディタ（Legacy）⇄ 現行エディタ（New）メニュー・用語完全対照表
  - `UX` → `App`（`Views` / `Format Rules`）
  - `Behavior > Actions` → `Actions`
  - `Behavior > Offline/Sync` → `Settings > Performance` / `Offline mode`
  - `Info > Properties` → `Settings > Information`
  - `Manage > Integrations` → `Settings > Integrations`
  - `Manage > Author` → `Manage > Collaborate & Publish`
  - `Regenerate Structure` → `Regenerate schema`
  - 旧 `INPUT()` 廃止 → `[_INPUT]` 構文 ほか主要変更点一覧
- **巻頭-3** 症状別・やりたいこと別「最速逆引きインデックス」
  - 「目的のViewの項目順を変えたいのに設定画面が見つからない」→ 第10章
  - 「共有ドライブにスプレッドシートを置いたのに添付ファイルがマイドライブに入る」→ 第9章
  - 「Botの通知メールに対象Viewを埋めたい」→ 第18章
  - 「スプレッドシートの列順を変えたらアプリが壊れた」→ 第7章
  - 「デフォルトのまま社内公開したら権限エラーが連鎖した」→ 第20章
  - 「式の中に出てくる `[_THIS]` や `[_THISROW]` の意味がわからない」→ 第13章
  - 「アプリをコピーしたら別ファイルのマスタが合体しGASも止まった」→ 第5章・第22章
  - 「`IMPORTRANGE` / `QUERY` のシートでメール列がKeyにできない」→ 第7章
  - 「グループ化見出しだけ色を変えたいのにFormやDetailまで色が変わる」→ 第11章
  - 「エラーでViewが消えて復旧できない」→ 第5章・付録A
  - 「`Manage > Monitor` の英語ログが読めない」→ 第21章
  - 「社内アプリが野良化・行方不明になっている／Googleサイトで管理したい」→ 第22章
  - 「アプリオーナーを引き継ぎたい／退職前に何を移管すべきか知りたい」→ 第22章
  - 「Googleドライブのフォルダ参照アプリでサブフォルダを作ったら何も出なくなった」→ 第23章
  - 「Table表示の列幅が狭すぎて毎回手動調整になる」→ 第23章
  - 「GASとAppSheetを連動させたら `onEdit` が動かない／本番コードが壊れた」→ 第19章

---

## 第1部　AppSheetの全体像と「英語UI・独自用語」の壁を壊す

### 第1章　AppSheetの動作原理とライセンスの現実
- **1-1** AppSheetの正体（コード生成ツールではなく、データソースの上に被せる実行エンジン）
- **1-2** 3層アーキテクチャと同期の仕組み（端末ローカルキャッシュ・AppSheetサーバー・クラウドデータソース）
- **1-3** ライセンス体系と「作成者ライセンス伝染」の罠（無料Prototype／Google Workspace同梱のAppSheet Core／Starter／Enterprise Plus／User Pass／Publisher Pro）
- **1-4** アプリ作成の4ルート（既存スプレッドシート／テンプレート／AppSheet Database／Gemini for App Creation）と実務での選び方

### 第2章　現行エディタの画面構造と迷わない操作導線
- **2-1** 3ペイン構成（左ナビ・中央設定ペイン・右ライブプレビュー）の全体像
- **2-2** ライブプレビューの罠と必須操作（プレビュー操作は本番データを書き換える仕様、`Edit` トグルによるVisual Editing、`Preview app as` による他ユーザーなりすまし、下部 `View:` / `Table:` ショートカット）
- **2-3** 上部バーの機能整理（`Save` と `Save & verify data` の違い、`Errors & Warnings` パネルと `Go to problem`、`Share` ダイアログ、`My account`）
- **2-4** 左ナビゲーション全9項目のマップ（`Data`／`App`／`Actions`／`Automation`／`Chat apps`／`Intelligence`／`Security`／`Settings`／`Manage`）

### 第3章　AppSheet独自用語・英語概念 徹底辞典（英和・和英）
- **3-1** データ構造の用語（Table／Column／Row／Key／Label／`_RowNumber`／Virtual Column／Slice／Ref／Reverse Reference／`Is a part of?`／EnumとEnumList）
- **3-2** 画面・UIの用語（View／Primary Navigation／Menu Navigation／Ref View／System Generated View／Inline View／Quick Edit／Format Rules／Action／Event Actions）
- **3-3** 自動化・連携の用語（Automation／Bot／Event／Process／Step／Task／Branch on a condition／Wait／Call a process／Webhook／Embedded app view email）
- **3-4** 権限・公開・運用の用語（Prototype／Deploy／Security Filter／Access mode：`as app creator` vs `as app user`／Domain Authentication／Allowlist／Stable Version／Audit History／Default app folder）

---

## 第2部　現行エディタ全設定メニュー・全項目完全辞典

### 第4章　`Settings` メニュー全項目リファレンス（英日対訳・推奨設定・危険度付き）
- **4-1** `Settings > Information`（`App info`、`App properties`、`Default app folder`、`App documentation`、利用規約・プライバシー設定）
- **4-2** `Settings > Theme & brand`（テーマ・カラー・ロゴ・Launch image・フォント・ヘッダー表示制御）
  - **【コラム】** 初期アイコンの少なさが招く「別アプリの誤起動事故」と、Google Fonts PNG＋共有ドライブによるカスタムアイコン運用
- **4-3** `Settings > Data`（`Relationships`［Specによるテーブル関連図・一覧］、`Expressions`［`Blank value comparison mode: Legacy` vs `Consistent`］、データ処理オプション）
- **4-4** `Settings > Views` の3セクション完全解説
  - `4-4-1` `General`（`Starting view`、`Start with About`、`Desktop mode` のON/OFF影響、`Image upload size`、`System Buttons` の `Disable share button` など）
  - `4-4-2` `View type options`（Form／Detail［`Include Show columns in detail views` ほか］／Table／Map／Chartの共通既定値）
  - `4-4-3` `Localization`（Save／Cancel／Add／Edit／Delete／Search／Syncなどの日本語化と式による切替）
- **4-5** `Settings > Performance`（`Delayed sync`、`Automatic updates`、`Delta sync`、`Server caching` の仕組みと同期遅延トレードオフ）
- **4-6** `Settings > Offline mode`（オフライン起動条件、`Store content for offline use`［画像・PDFの端末保存と相対パス要件］）
- **4-7** `Settings > Integrations`（AppSheet APIの有効化 `IN: from cloud services to your app` と `Application Access Key`、地図・ジオコーディング、バーコードスキャナ、Firebase設定）

### 第5章　`Security`・`Manage`・`My account` 全項目リファレンス
- **5-1** `Security > Require Sign-In`（`Require user sign-in?`、`Authentication provider`、`Allow all signed-in users` と2つの責任同意トグル）
- **5-2** `Security > Domain Authentication`（認証ドメイン連携・Googleグループ認証の設定項目）
- **5-3** `Security > Security Filters`（テーブル別の行遮断と `Access mode` 設定）
- **5-4** `Security > Options`（`Allow app embedding`、`Require Image and File URL signing`、`Secure image access`、`Secure PDF access`、`Encrypt device data`、`Treat all data columns as Sensitive` と副作用一覧）
- **5-5** `Manage > Deploy`（`Deployment Check`、デプロイ実行、`Return to prototype state`、アプリ一時停止、`Branded Apps`）
  - **【コラム】** Viewが真っ白／完全消失したときの「AIに聞く前の」3ステップ緊急復旧手順（無料Prototype状態では `Version History` 復元が使えない罠）
- **5-6** `Manage > Versions`（`Version History` からの復元手順、`Stable Version` の切り替え、`Upgrade` による差し替え）
- **5-7** `Manage > Collaborate & Publish`（共同編集者 `Co-authors`、`Transfer` によるオーナー移管、`Copy App`、ポートフォリオ公開の注意点）
  - **【コラム】** `Copy App` の初期設定（`Make a copy of the data` ON）で別ファイルの人事マスタが合体し、GASトリガーが全滅する事故
- **5-8** `Manage > Monitor`（各監視ツールの入口と保持期間概要 ※詳細は第21章で完全解読）
- **5-9** `My account > Settings` と `Editor settings`（アカウント既定の `Default folder path`、外部データソース接続、Apps Script管理）

### 第6章　`Data` テーブル設定＆全カラムプロパティ完全辞典
- **6-1** テーブル設定の全項目（`Are updates allowed?` の動的制御、`Storage`［`Source Path` / `Source Id` / `Worksheet Name`］、`Security`［`Filter out all existing rows?` / `Access mode` / `Shared?` / `Partition`］、`Localization`［`Table locale` を日本語に合わせる重要性］）
- **6-2** 全データ型（Column Type）完全カタログ
  - テキスト・数値・日時系（Text／LongText／Name／Number／Decimal／Price／Percent／Date／Time／DateTime／Duration／Yes/No）
  - 選択・参照系（Enum／EnumListと `Base type` 設定／Ref）
  - ファイル・位置・連絡先系（Image／File／Thumbnail／Signature／Drawing／Address／LatLong／XY／Email／Phone／URL／Color／Progress）
  - 自動記録・装飾系（ChangeTimestamp／ChangeCounter／ChangeLocation／Show［Page_Header・Section_Header・Text・URL・Image・Video］）
- **6-3** カラムプロパティ全チェックボックス＆式欄の完全解説
  - 識別・検索系（`Key?`、`Label?`、`Search?`［非表示列も検索対象になる仕様］、`Scan?`、`NFC?`、`PII?`）
  - 計算・初期値系（`App formula` vs `Initial value` vs `Spreadsheet formula`、`Reset on edit?`）
  - 制約・表示制御系（`Show?`［`Show_If`］、`Editable?`［`Editable_If`］、`Require?`［`Required_If`］、`Valid If` と `Invalid value error`、`Suggested values`、`Allow other values` のAppSheet DB非対応仕様）
  - 入力補助・保存先系（`Display name`、`Description`、`Input mode`、`Image/File folder path`）

---

## 第3部　データ設計・スプレッドシートの地雷・共有ドライブの罠を潰す

### 第7章　スプレッドシート＆DB構造の「壊れる罠」徹底解体
- **7-1** なぜカラムの並び順や列名を変えただけでバグるのか（AppSheetスキーマとシート実体の内部マッピング）
- **7-2** `Regenerate schema` の安全な手順と落とし穴（取り消し不可仕様と `Version History` による復旧）
- **7-3** Googleフォーム回答シート連携時の「ヘッダーメモ上書き事故」とその回避手順
- **7-4** 致命的バグの元凶「`_RowNumber` を Key にしてはいけない」理由と、`UNIQUEID()`・複合キー（`_ComputedKey`）・関数列Key不可仕様
- **7-5** `IMPORTRANGE()` / `QUERY()` / `ARRAYFORMULA` の衝突メカニズムとゴースト挙動
  - **【コラム】** 社内名簿を `IMPORTRANGE()` で引っ張ってはいけない理由（メール列がユニークKeyにならない原因と、`Read-Only` 直結／GAS静的スナップショットへの移行）
- **7-6** 結合セル・途中空行・シート内複数表・先頭ゼロ落ち・日付書式ズレが起こす同期エラー
- **7-7** Googleスプレッドシート vs AppSheet Database vs Cloud SQL／BigQuery vs Googleドライブフォルダ（`Collection of files`）の選定基準

### 第8章　リレーション（`Ref`）・Virtual Column・Slice・User Settingsの定石
- **8-1** 親子テーブル設計の原則（`Ref` 列、`Source table`、`Is a part of?` の連動削除と同時入力、子Bot不発の制約）
- **8-2** 自動生成される `Related ○○s`（`REF_ROWS()`）の中身とカスタマイズ法
- **8-3** 多対多リレーションの実装比較（中間テーブル設計 vs `EnumList`［Base type: Ref］）
- **8-4** `Virtual Column` の再計算タイミングと、同期時間が爆発するアンチパターン
- **8-5** `Slice` の正しい使いどころ（行フィルタ・列絞り込み・列順制御・操作権限の分離）とセキュリティ代替NGの理由
- **8-6** `User Settings` の実態（端末ローカル保存の隠しテーブル・寿命・エミュレータ初期化挙動・認証に絶対使ってはいけない理由）

### 第9章　共有ドライブ運用と「添付ファイルがマイドライブに逃げる」問題の完全解決
- **9-1** なぜスプレッドシートを共有ドライブに置いたのに、ファイルやPDFが自分のマイドライブに格納されるのか（2つの基準パスの分離構造）
- **9-2** `Image/File folder path` の先頭に `/` を書いた瞬間に保存先がズレる罠と、式を使った動的フォルダ振り分け
- **9-3** `Settings > Information > App Properties > Default app folder` と `My account > Settings > Default folder path` の使い分け
- **9-4** 共有ドライブパス指定の構文と落とし穴（`/[TeamDrive]共有ドライブ名/...` と `/[SharedDrive]共有ドライブ名/...` の挙動差、マイドライブ直下に同名フォルダが作られてしまう誤動作）
- **9-5** 既存アプリをマイドライブから共有ドライブへ移行する実務手順（フォルダ移動非対応の仕様、`Default folder path` 変更＋`Copy App`＋`Upgrade` でURLを維持する方法）
- **9-6** Googleドライブのショートカット回避策の限界（作成者退職時のリンク崩壊リスク）と、共有ドライブ＋専用アカウント運用の設計
- **9-7** 画像やPDFが「404・表示不可」になる全原因チェックリスト（相対パス不整合・ファイル名変更・`Secure image access`・`Disable Timestamp?`・`Audit History` で実出力パスを追う方法）
- **9-8** 共有ドライブ運用のベストミックス設計（ドライブ分割・権限・パス・所有モデル）
  - `9-8-1` 役割別3区分設計（共通マスタ用共有ドライブ／業務アプリ別フォルダ／共通UI資産フォルダ）
  - `9-8-2` Googleドライブ権限とAppSheet権限の分離ミックス（開発者のみドライブ権限付与＋一般ユーザーは `as app creator` で直アクセス遮断）
  - `9-8-3` アカウント既定・アプリ個別・列個別の3つのパス設定を矛盾なく噛み合わせる基準表
  - `9-8-4` 共有ドライブ上限（40万アイテム・20階層）を見据えた年度アーカイブ設計と所有モデル比較
- **9-9** フォームアップロードファイルの保存フォルダ動的指定と「勝手に変わるファイル名」制御の3手法（子テーブルKey命名／スタンドアロンGASリネーム＋相対パス書き戻し／表示名分離）

---

## 第4部　Viewと画面設計の迷宮を抜け出す

### 第10章　「目的のViewの項目を並び替えたいのに設定場所が分からない」を解決する
- **10-1** 迷子を生む根本構造：4つのView配置区分と `System Generated` の存在（`Primary Navigation`／`Menu Navigation`／`Other Views`［`Ref`］／`System Generated`［`_Detail`・`_Form`・`_Inline`］）
- **10-2** 今開いている画面の親Viewを3秒で特定する手順（右プレビュー下部の `View:` / `Table:` リンクと `Edit` トグル）
- **10-3** 「一覧（Table）の列順を変えたのに詳細（Detail）や入力（Form）が変わらない」理由と4ビュー独立管理ルール
- **10-4** 列順を決める3階層と優先順位（①データソース／テーブル順 → ②Sliceの `Slice Columns` 順 → ③Viewの `Column order: Manual` と `All other columns` の挙動）
- **10-5** 親Detailの中に埋め込まれる子一覧（`_Inline` View）の列順・表示形式を変える手順（Slice連動と `Nested table` 設定）
- **10-6** `Show` 型カラムでフォームのページ分割・見出し・Detailカードブロック・**「グレーアウトしない読み取り専用テキスト」**を作る手順（`Show_If` で実カラムを隠し、`Show` 型VCで代替表示する手法）

### 第11章　全11種Viewタイプ完全リファレンス＆新デスクトップUI設計
- **11-1** 一覧系Viewの全オプション（`Table`［`Enable QuickEdit`・`Column width` と `Save & verify data` 幅サンプリング仕様・`Group by`・`Group aggregate`］／`Deck`［Nested table・アクションバー］／`Card`／`Gallery`）
- **11-2** 詳細・入力系Viewの全オプション（`Detail`［`Quick edit columns`・`Header columns`・`Side-by-side`・`Max. nested rows`・`Slideshow mode`・`Multicolumn`］／`Form`［`Form Style`・`Auto save`・`Auto re-open`・`Finish view`・`Event Actions: Form Saved`］）
- **11-3** 可視化・複合系Viewの全オプション（`Calendar`／`Map`／`Chart`／`Dashboard`［`Interactive mode` 連動］／`Onboarding`）
- **11-4** 新デスクトップUI（Desktop mode）完全ガイド（一覧＋詳細の並列ペイン、インライン編集 `Desktop behavior`、旧Dashboardからの移行判断、レガシーUIとの差異）
- **11-5** `Format Rules`（条件付き書式・アイコン・配色）の優先順位と描画負荷
  - **【コラム】** グループ化見出しを赤くしたらFormもDetailも真っ赤になった事故と、`CONTEXT("ViewType")` を使ってVirtual Columnなしで解決する手法

---

## 第5部　式（Expression）・表記ルール・`_THIS`完全解体＆関数辞典

### 第12章　DB・テーブル・シート・カラムの表記ルールと式の文法
- **12-1** 場所によって書き方が変わる謎を解く「4つの基本記法」（`[カラム名]`／`テーブル名[カラム名]`／`[Ref].[カラム名]`／`"テーブル名"` リテラル）
- **12-2** シート名（スプレッドシートのタブ名）とAppSheet上のTable名の決定的な違い
- **12-3** デリファレンス徹底マスター（単段、多段チェーン、リストデリファレンス `[Related 明細s][小計]` による高速集計）
- **12-4** 型システムと暗黙変換の罠（単一値とList型の境界、`Number / Number` の整数除算切り捨て仕様、`Blank value comparison mode` による空値比較の食い違い）
- **12-5** 演算子とリスト演算（`&` vs `CONCATENATE()`、リスト結合 `+` と差分 `-` による重複除去テクニック）
- **12-6** `Expression Assistant` の実戦操作（型エラーの読み解き、`Test` 画面での全行検証）

### 第13章　意味が分からない「`_THIS` 一族」と評価コンテキストの完全図解
- **13-1** 先頭のアンダースコア `_` の意味（AppSheetが内部予約したシステム変数）
- **13-2** `[_THIS]` とは何か：「いま式を書いているそのカラム自身の値」
- **13-3** `[_THISROW]` の正体と「視点（評価コンテキスト）の切り替え」（なぜ `SELECT()` 内で `[ID] = [ID]` が全行一致するのか）
- **13-4** `[_THISROW-1]` / `[_THISROW-2]`（入れ子 `SELECT()` やテンプレート多段 `<<Start:>>` で親行を掴む記法）
- **13-5** `[_THISROW_BEFORE]` と `[_THISROW_AFTER]`（Bot更新イベント限定の変更前後比較）
- **13-6** `[_THISUSER]`（`[_THISUSER].[項目名]` と `USERSETTINGS()` の関係）
- **13-7** `[_INPUT]`（旧 `INPUT()` 廃止後の最新構文：`[_INPUT].[入力名]` の値渡しと制約）
- **13-8** その他の自動生成システム列（`[_RowNumber]`・`[_ComputedKey]`・`[_ComputedName]`・`[_ComputedAddress]`）

### 第14章　AppSheet全組み込み関数リファレンス辞典（カテゴリ別完全網羅）
- **14-1** 抽出・検索・集計・リスト系（`SELECT()`／`FILTER()`／`LOOKUP()`／`REF_ROWS()`／`ORDERBY()`／`SORT()`／`TOP()`／`INDEX()`／`ANY()`／`UNIQUE()`／`COUNT()`／`SUM()`／`AVERAGE()`／`MIN()`／`MAX()`／`MINROW()`／`MAXROW()`／`IN()`／`INTERSECT()`／`LIST()`／`SPLIT()`）
- **14-2** 条件分岐・論理・空値判定（`IF()`／`IFS()`／`SWITCH()`／`AND()`／`OR()`／`NOT()`／`ISBLANK()`／`ISNOTBLANK()`）
- **14-3** テキスト・フォーマット・抽出（`CONCATENATE()`／`TEXT()`／`LEFT()`／`RIGHT()`／`MID()`／`LEN()`／`FIND()`／`CONTAINS()`／`STARTSWITH()`／`ENDSWITH()`／`SUBSTITUTE()`／`TRIM()`／`LOWER()`／`UPPER()`／`INITIALS()`／`EXTRACT...()` 系／`ENCODEURL()`／`HYPERLINK()`）
- **14-4** 日付・時刻・期間（`TODAY()`／`NOW()`／`TIMENOW()`／`UTCNOW()`／`DATE()`／`TIME()`／`DATETIME()`／`YEAR()`／`MONTH()`／`DAY()`／`WEEKDAY()`／`WEEKNUM()`／`ISOWEEKNUM()`／`EOMONTH()`／`EOWEEK()`／`WORKDAY()`／`HOUR()`／`MINUTE()`／`SECOND()`／`TOTALHOURS()`／`TOTALMINUTES()`／`TOTALSECONDS()`）
- **14-5** 数値・丸め・ID生成（`ROUND()`／`FLOOR()`／`CEILING()`／`ABS()`／`MOD()`／`POWER()`／`SQRT()`／`DECIMAL()`／`NUMBER()`／`RANDBETWEEN()`／`UNIQUEID()`）
- **14-6** ディープリンク（`LINKTOVIEW()`／`LINKTOROW()`／`LINKTOFILTEREDVIEW()`／`LINKTOFORM()`／`LINKTOPARENTVIEW()`／`LINKTOAPP()`）
- **14-7** ユーザー・実行環境・位置情報（`USEREMAIL()`／`USERNAME()`［非推奨・空文字罠］／`USERROLE()`／`USERSETTINGS()`／`USERLOCALE()`／`CONTEXT()`／`HERE()`／`DISTANCE()`／`LAT()`／`LONG()`／`LATLONG()`／`XY()`）

### 第15章　実務逆引き「コピペで動く鉄板式パターン集」
- **15-1** 依存ドロップダウンと `Valid If` 過去データ編集デッドロック回避（`Suggested values` と `[_THIS]` 許容）
- **15-2** 重複登録チェック（新規登録では弾き、既存行の編集時は自分自身を除外する式）
- **15-3** 案件連番採番の完全実装（スタンドアロンGAS＋`LockService`＋`Return Value` による `案件26-0015` 形式の年度連番設計、および「最終行のみチェック」の同時登録漏れバグ修正）
- **15-4** ステータス・ロール連動の編集ロックと入力必須制御
- **15-5** 複数条件の動的検索画面（検索条件専用テーブル＋Slice＋Dashboard構成）
- **15-6** 作成者・更新者・作成日時・更新日時の最短自動設定（`ChangeTimestamp` と Bot更新で更新者が消えない `Reset on edit?` 条件式）

---

## 第6部　Actions・Automation（Bot）・メールView埋め込み・外部連携

### 第16章　`Actions` 全種類挙動完全解説（全17種リファレンス＆連動設計）
- **16-1** アクションの実行モデルと共通設定（クライアント実行 vs クラウド実行、トリガー3経路、共通プロパティ、System Actions）
- **16-2** ナビゲーション系（`App:` 全7種）の個別挙動と制約（`copy this row and edit`／`export CSV`／`go to another app`／`go to another view`／`import CSV`／`open a form to add`／`open a form to edit`）
- **16-3** データ変更系（`Data:` 全4種）の個別挙動と罠（`add a new row to another table`［Key一致時のUpsert仕様］／`delete this row`／`execute an action on a set of rows`／`set the values of some columns`［Key・App formula・Change系更新不可制約と `[_INPUT]`］）
- **16-4** 外部連携系（`External:` 全5種）の個別挙動と誤解の解消（`go to a website`／`open a file`／`start a phone call`／`start a text message`／`start an email`）
- **16-5** 複合実行系（`Grouped: execute a sequence of actions`）の直列挙動と打ち切り仕様（デスクトップ／新モバイル環境で遷移系が1つ目の時点で終了するルール）
- **16-6** `Prominence`（ボタン配置4種）の表示ルールと `Display inline` で列値が消える罠の回避策
- **16-7** `Event Actions`（Form Saved／Row Selected／Swipe）による保存後自動遷移・連動処理

### 第17章　`Automation`（Bot）の内部構造と全コンポーネント辞典
- **17-1** Botの4要素（`Event` → `Process` → `Step` → `Task`）とコンポーネント再利用（`Linking`）
- **17-2** `Event` 全設定リファレンス（Data change・`[_THISROW_BEFORE]` 比較、Schedule・`ForEachRowInTable`、Gmailイベント）
- **17-3** `Step` によるフロー制御（`Run a task`／`Run a data action`／`Branch on a condition`／`Wait`／`Call a process`／`Return values`）
- **17-4** `Task` 全種別リファレンス（`Send an email`／`Send a notification`／`Send an SMS`／`Call a webhook`／`Create a new file`／`Call a script`／AIタスク）
- **17-5** Botが動かないときの切り分け手順（`Automation Monitor`、`Test` ボタン、`Prototype` 制限、`Trigger other bots`）

### 第18章　完全攻略！Botメール通知への「対象View埋め込み」とPDF帳票生成
- **18-1** 方法①：Embedded app view email（動的メール）でGmailの中に対象Viewを直接埋め込む
  - 対応View（`Detail` / `Form` のみ）、メール内編集に必須の `Quick edit columns`
  - 実務で必ず踏む8つの制限と対処（Gmail限定／Workspace＋個人設定双方の動的メール有効化／Googleグループ・転送で静的化／200KB上限／30日期限／非対応列と `CONTEXT("View")` 非対応／`Secure image access` 衝突／外部ドメイン50通/日クォータ）
- **18-2** 方法②：カスタムメールに「該当レコードのViewへ一発で飛ぶURLリンク」を埋め込む（`LINKTOROW()`＋`ENCODEURL()`）
- **18-3** メール本文＆PDF帳票テンプレート設計（Googleドキュメント／HTML／Microsoft Wordテンプレート）
- **18-4** テンプレート構文辞典（`<<[カラム名]>>`、`<<Start:>>`〜`<<End>>`、`<<If:>>`〜`<<EndIf>>`、多段ネスト時の `[_THISROW-1]`、用紙・余白設定）
- **18-5** 生成PDFをアプリから1タップで開く仕組み（`Create a new file`＋`Disable Timestamp?` ON＋相対パス保存＋`External: open a file`）

### 第19章　Google Workspace・GAS・Gemini・外部API連携
- **19-1** Google Apps Script（GAS）連携完全ガイド：BADパターン7選とGOODパターン6選
  - `19-1-1` `Call a script` の基本設定と仕様前提（スタンドアロンGAS必須、`Return Value` 型マッピング、常にオーナー権限＋Headデプロイ実行）
  - `19-1-2` GAS連動の **BADパターン7選**（コンテナバインド依存、AppSheet更新で動かない `onEdit`、シート直書き競合、非同期／タイムアウト衝突、スケジュール `ForEachRowInTable`＋`Return Value` の最終行のみ更新罠、マイドライブ放置、本番Head直接編集）
  - `19-1-3` GAS連動の **GOODパターン6選**（スタンドアロンGAS＋共有ドライブ＋ID指定、`Return Value` 経由のAppSheet側書き戻し、外部からのAppSheet API更新、時間主導マスタ静的書き出し、2段Bot構成、開発・本番プロジェクト分離）
- **19-2** Google Chat apps：ChatスペースからAppSheetデータを直接検索・登録・通知する構成手順と制限
- **19-3** Gemini in AppSheet（`Gemini for App Creation` とサンプルデータ削除の注意点、`Gemini in AppSheet Solutions` のAIタスクによる抽出・分類とEnterprise Plus／クレジット管理）
- **19-4** 従来の `Intelligence`（OCR・予測モデル）と最新AIタスクの使い分け
- **19-5** 外部連携の実務：`Call a webhook`、AppSheet API（`Application Access Key` とCRUD）、Integration Connectors

---

## 第7部　社内公開の「権限ドミノ」回避・監視・野良化防止・現場事故・禁忌総覧

### 第20章　社内公開で起きる「権限・セキュリティのドミノ崩壊」完全防衛マニュアル
- **20-1** デフォルト設定のまま社内公開すると何が連鎖的に破綻するのか（典型ドミノ6パターン）
- **20-2** 認証とアクセス制御の4層設計（認証プロバイダ／許可リスト・ドメイン共有・Domain Authentication／テーブル操作権限／Security Filter）
- **20-3** `Access mode: as app creator` vs `as app user` の罠（`as app user` 選択で全利用者へシート直共有・保存フォルダ権限・OAuthフルスコープ同意が連鎖要求される構造）
- **20-4** Security Filterの設計強度と組織再編・人事異動への完全対応
  - `20-4-1` `Security Filter` vs `Slice` vs `Show_If` のセキュリティ強度比較
  - `20-4-2` 人事異動・組織再編で破綻しないSecurity Filter設計（共通人事マスタ `Read-Only` 直結、`IN()`＋新旧部署コード履歴マスタ、兼務・特例権限テーブル合算）
  - `20-4-3` 承認フロー×人事異動で案件を承認不能・孤立させない設計定石（承認予定のロール動的判定と実績スナップショット分離、申請者異動時の `OR` 閲覧保護、滞留・宙ぶらりん監視Slice＋週次Bot）
- **20-5** `Security > Options` の強化設定が引き起こす副作用マトリクス（`Secure image access`／`Secure PDF access`／URL署名ONによるメール・PDF・外部表示の破損）
- **20-6** `Domain Authentication`（Googleグループ認証）導入時の「手動招待ユーザー無効化」の罠と、独自ユーザーマスタによるロール設計
- **20-7** 社内公開前チェックリスト全20項目

### 第21章　監視メニュー（`Manage > Monitor`）完全解読とパフォーマンス高速化
- **21-1** `Manage > Monitor` 全4画面・全英語項目 日本語完全解読ガイド
  - `21-1-1` 全体マップ：4画面（`Usage Statistics`／`Audit History`／`Automation Monitor`／`Performance Profile`）で「何が分かるか」早見表
  - `21-1-2` `Usage Statistics` の読み方（月次・日次ユニークユーザー数、ライセンス超過警告、週次サマリーメール）
  - `21-1-3` `Audit History`（`Launch log analyzer`）完全日本語ガイド（フィルタ英語全訳、詳細JSONの読み方、`By User` の `-1`/`-2` の意味、最大5分反映遅延と保持期間7日/53日、エラーアラート設定）
  - `21-1-4` `Automation Monitor` の読み方（`Metrics`／`Runs`／`Document Parses`、失敗Stepのエラー文特定）
  - `21-1-5` `Performance Profile`（`Launch performance analyzer`）の読み方（`Recommendations`、VC式ではなく「テーブル読み込み待ち」が遅い罠の見抜き方）
- **21-2** 同期が遅くなる5大原因（VC内の重い `SELECT()` 連鎖、`Security Filter` 未設定、シート側の巨大関数、`Read-Only` 未設定、画像リサイズ未設定）
- **21-3** `Security Filter` による同期高速化（スプレッドシートとSQL／AppSheet Databaseでの実行位置の違い）
- **21-4** `Delta sync`・`Server caching`・`Delayed sync`・`Data Partitioning` の使い分けとキャッシュ不整合リスク
- **21-5** 大規模データ移行の判断基準（スプレッドシート限界値と AppSheet Database / Cloud SQL / BigQuery 移行手順）

### 第22章　チーム開発・オーナー引き継ぎ・Googleサイト管理ポータル・ガバナンス
- **22-1** 共同編集者（`Co-authors`）運用の競合回避と低工数UI標準化
  - `22-1-1` 同時編集上書き事故の防止ルール
  - `22-1-2` ドキュメントを読ませず作り込み工数もかけない「UI・アイコン標準化」（最小スケルトン殻アプリ＋日本語名共有アイコンフォルダ＋検索語チートシート）
- **22-2** 本番環境と検証環境の分離
  - `22-2-1` `Stable Version` 運用と `Upgrade` リリース手順
  - `22-2-2` DBを壊さず・増やさずにバージョン違い／検証環境を作る3つの回避手順（`Make a copy of the data` OFF、トランザクションのみ差し替え、スタンドアロンGAS分離）
- **22-3** アプリオーナーの引き継ぎ（`Transfer`）完全マニュアルと5つの落とし穴
  - `22-3-1` URL・再インストール不要で行う正規引き継ぎ手順（事前権限付与 → `Request Transfer`［48時間期限］→ `Transfer App` 承認）
  - `22-3-2` 引き継ぎ直後にアプリが止まる5つの落とし穴（AppSheet DB別移管必須／`Call a script` 再承認必須／マイドライブ残存データの消失リスク／ライセンス伝染逆転／監視アラート先）
  - `22-3-3` 退職・アカウント停止後の救出（Enterprise Plusの `Team root` 強制移管 vs Coreの制約）
- **22-4** AppSheetの野良化・シャドウIT化・行方不明を防ぐ「Googleサイト管理ポータル」設計（Good／Badパターン）
  - `22-4-1` 野良アプリ・類似アプリ乱立の3要因
  - `22-4-2` Googleサイトiframe埋め込みの技術的制約（`Allow app embedding`、独自ドメイン非対応、サードパーティCookie必須、全ページ埋め込み・スキャナ・プッシュ非対応、`Whole page` 指定）
  - `22-4-3` Googleサイト管理の **BADパターン4選**（思考停止の全面iframe埋め込み／情報不足のURLリンク集／別ドキュメント手順書放置／Prototypeと本番の混在）
  - `22-4-4` Googleサイト管理の **GOODパターン3選**（カタログ＋1枚手順書＋別タブ起動分離ポータル／用途限定iframe＋逃げ道リンク併設／AppSheet製「社内アプリ台帳」×Googleサイト連動）
- **22-5** 組織ガバナンス（AppSheet Admin Console、ガバナンスポリシー、アプリ作成制限、BigQuery監査ログ出力）

### 第23章　運用開始後に現場で起きる「リアル事故＆クレーム対応」完全事典
- **23-1** 【データソース事故】Googleドライブフォルダ参照（`Collection of files`）で後任がサブフォルダを作ったら画像が0件になった（非再帰仕様と回避設計）
- **23-2** 【UIクレーム対応】Table表示のカラム幅が狭すぎて毎回手動調整が必要・見間違いが起きる（`Wide`＋`Save & verify data` 幅サンプリング仕様と4つの解消策）
- **23-3** 【シート直接操作事故】担当者がスプレッドシートを直接開いて並べ替え・行削除・途中空行・数式上書きをしてデータ崩壊
- **23-4** 【同時編集事故】Aさんが古い画面を開いたまま保存してBさんの最新更新を丸ごと消した（行単位Last-writer-winsと24時間超オフライン再送の `UpdateExistingRecord`）
- **23-5** 【未同期・消失事故】「入力したのに反映されない・写真が消えた」の裏にあるブラウザタブ閉じ＆`Reset Changes` の悲劇
- **23-6** 【容量・速度事故】スマホ高解像度写真の大量アップによるドライブ容量圧迫と表示タイムアウト（`Image upload size` と `Thumbnail` 型）
- **23-7** 【文字化け・日付逆転クレーム】CSVエクスポートをExcelで開いたら文字化け＆「04/05」取り違え（`CSV file locale`）
- **23-8** 【経年劣化事故】運用半年後に突然同期不能：1000万セル上限と「値クリアだけの空行ゴミ」蓄積
- **23-9** 【ブラウザ翻訳事故】現場ユーザーがChromeの自動翻訳をONにして画面ラベルとドロップダウン値が崩壊
- **23-10** 【Bot暴走事故】`Trigger other bots` による無限ループと一括更新時の「通知メール100通爆撃」
- **23-11** 【属人化・退職事故】アプリオーナー退職・アカウント停止で全社アプリが一斉停止
- **23-12** 【Excel連携特有事故】Office 365 / SharePointで誰かがExcelを開きっぱなしにして `409` 保存エラーが多発

### 第24章　AppSheet 絶対禁忌「これやっちゃだめぇ！！」20大バッドパターン総覧
- **24-1** データ・スプレッドシートの禁忌（`UNIQUEID()` の `App formula` 誤記、`Reset on edit?` 上書き、通常フィルタ放置、一般公開シート＆31文字超タブ、0落ち＆型不一致、`Key` に氏名・社名、`Is a part of?` 連鎖削除とBot不発、AppSheet DBの `Allow other values`）
- **24-2** 式・型・計算の禁忌（`Blank value comparison mode: Legacy` 放置、整数除算 `Number / Number` 切り捨て、`USERNAME()` 使用、`Ref` のKeyとLabel混同）
- **24-3** フォーム・設定のデッドロック禁忌（`Valid If` による過去データ編集不能、`Show_If` 非表示×`Require?` 衝突、循環参照デッドロック、`Filter out all existing rows?` と重複チェック衝突、`Read-Only` 親テーブルとSlice/Action矛盾）
- **24-4** セキュリティ・開発・Botの禁忌（非表示列の `Search?` ONによる検索漏洩、エディタ同時編集の上書き消失、右プレビューでの本番データ破壊、キュー投入後のBot暴走停止不能）
- **24-5** 公開・改修前「現場猫チェックリスト」（全20項目の1ページ監査表）

---

## 巻末付録（実務リファレンス辞典）

- **付録A**：英語エラーメッセージ原文・画面消失症状 → 原因 → 日本語回復ヒント完全辞典
- **付録B**：`Settings > Views > Localization` 日本語化全キー翻訳一覧表
- **付録C**：AppSheet全組み込み関数 A–Z クイック索引（構文・戻り値の型・掲載節）
- **付録D**：システム変数（`[_THIS]`〜`[_INPUT]`）＆テンプレートタグ（`<<Start:>>`・`<<If:>>` 等）1枚チートシート
- **付録E**：`Actions` 全17種 実行可否マトリクス早見表（クライアント／Bot／オフライン／PC・モバイル／Row・Table単位）
- **付録F**：仕様書PDF×Python×ヘッドレスブラウザ×GASによる「手順書自動生成＆Googleサイト自動反映」パイプライン完全技術解説
  - `F-1` 全体アーキテクチャ（`Settings > Information > App documentation` 出力 → Python構造抽出 → Playwright自動撮影 → Base64埋め込み単体HTML → GAS経由Googleサイト反映）
  - `F-2` AppSheet仕様書PDFからView・メニュー・項目構造を抽出するPythonパース設計
  - `F-3` Google認証を突破するPlaywrightセッション再利用（`storage_state`）とディープリンク巡回撮影の実装要点
  - `F-4` 画像インライン化単体HTMLビルドと容量・画質チューニング
  - `F-5` 新Googleサイトにページ編集APIがない制約の回避設計（共有ドライブHTML上書き＋`HtmlService`［`ALLOWALL`］Webアプリ埋め込み／Googleドキュメント変換埋め込みの比較とセキュリティ設定）
