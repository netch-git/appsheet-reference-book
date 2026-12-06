# 『AppSheet 最新完全リファレンス＆実務設計辞典（仮）』

Google AppSheet の現行エディタ（New Editor）および最新仕様を基準とした、実務向けリファレンス＆運用防衛マニュアルの執筆リポジトリ。

## 対象読者と基準環境

- **対象読者**：入門チュートリアルを終えた後に実務導入・社内展開の壁にぶつかっている開発者、情シス・DX推進担当者、チーム運用管理者
- **基準環境**：現行AppSheet新エディタ（New Editor）／新デスクトップUI（`Desktop mode`）／`AppSheet Database`／`[_INPUT]` 構文／Gemini in AppSheet
- **構成方針**：1本のサンプルアプリを作って終わる入門書の型を捨て、メニュー・用語・関数・設計・運用事故・禁忌をすべて逆引き・網羅できる「辞典＋実務防衛マニュアル」として編纂する（全7部24章＋巻末付録A〜F、想定550〜650ページ級）

## リポジトリ構成

| パス | 内容 |
| :--- | :--- |
| [`appsheet_book_toc.md`](./appsheet_book_toc.md) | 書籍の完全目次（巻頭特集・第1部〜第7部・付録A〜F） |
| [`book/STYLE_AND_GLOSSARY.md`](./book/STYLE_AND_GLOSSARY.md) | 文体・表記・禁止語・章ファイル構成・運用ゲート規則 |
| [`book/scripts/verify_humanized_text.py`](./book/scripts/verify_humanized_text.py) | 執筆テキストの静的文体監査スクリプト |
| `book/00_front_matter.md` | 巻頭特集：古い情報に振り回されないための準備ガイド |
| `book/01_chapter01.md` 〜 `book/24_chapter24.md` | 本編（第1章〜第24章） |
| `book/91_appendix_a.md` 〜 `book/96_appendix_f.md` | 巻末付録（付録A〜付録F） |

## 執筆進捗

- [x] 全体構成・完全目次（[`appsheet_book_toc.md`](./appsheet_book_toc.md)）
- [x] 執筆スタイル＆静的監査リンター整備
- [x] 巻頭特集：古い情報に振り回されないための準備ガイド（[`book/00_front_matter.md`](./book/00_front_matter.md)）
- [x] 第1章：AppSheetの動作原理とライセンスの現実（[`book/01_chapter01.md`](./book/01_chapter01.md)）
- [x] 第2章：現行エディタの画面構造と迷わない操作導線（[`book/02_chapter02.md`](./book/02_chapter02.md)）
- [x] 第3章：AppSheet独自用語・英語概念 徹底辞典（[`book/03_chapter03.md`](./book/03_chapter03.md)）
- [x] 第4章：`Settings` メニュー全項目リファレンス（[`book/04_chapter04.md`](./book/04_chapter04.md)）
- [ ] 第5章〜第6章（第2部残り）：`Security`・`Manage`・`My account`／`Data` テーブル＆カラム辞典
- [ ] 第3部〜第7部（第7章〜第24章）および巻末付録（A〜F）

## 品質監査の実行方法

各章の完了時に以下のコマンドを実行し、全項目 `PASS`（違反 `0`、文長 `CV >= 0.45`、文頭接続詞率 `<= 10%`）を確認している。

```bash
python3 book/scripts/verify_humanized_text.py book/00_front_matter.md book/01_chapter01.md book/02_chapter02.md book/03_chapter03.md book/04_chapter04.md
```
