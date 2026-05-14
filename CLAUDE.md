# プロジェクト概要

シンガポールの体験プログラム会社 UBE Singapore (ubesg.com) の英語カタログ「UBE Services Deck 2025」(81ページPDF)を日本語化した単一HTMLサイト。

## ユーザーについて

- **プログラミングは完全な初心者**
- 日本語でやり取り(簡単・わかりやすい言葉で)
- HIS Singapore勤務 → このカタログを日本本社の営業や代理店向け資料として活用予定
- 保有アカウント: Supabase(有料) / Vercel / GitHub

## これまでの経緯

1. 英語版PDF (`~/Downloads/UBE Services Deck 2025.pdf`、81ページ、19MB) を構造化抽出
2. 76プログラムを日本語に翻訳(企業訪問48 + ワークショップ12 + ツアー16)
3. Wateroam版と同じデザイン言語で単一HTMLを生成

## 構成

- `index.html` … 単一ファイル(HTML + インラインCSS、141KB)
- `build.py` … HTML生成スクリプト
- `_translations.py` … 翻訳データ(編集可能)
- `_parsed.json` … 構造化抽出データ
- `server.js` … ローカル動作確認用Node.jsサーバー(port 8767)

セクション構成(HTML内のコメント `<!-- ========== NAME ========== -->` で区切り):

1. HERO(タイトル + 4スタッツ)
2. INTRO(カタログ説明 + 4ミニカード)
3. COMPANY VISITS(企業訪問48件)
4. WORKSHOPS(ハンズオン体験12件)
5. TOURS(ガイド付きツアー16件)
6. FOOTER(問い合わせ先)

各プログラムカードの構造:
- アイコン(絵文字、業種・カテゴリ別)
- タイトル(日本語) + 英語名
- タグ(type / sector / technology / duration)
- 解説文(3-5文)
- 学べる3つのポイント(タイトル+説明)

## デザイン仕様

Wateroam版とCSS変数を共有(`<style>` 内冒頭の `:root`):

| 変数 | 値 | 用途 |
|------|-----|------|
| `--navy-deep` | `#0A1F3D` | 濃いネイビー(背景) |
| `--navy` | `#133862` | 標準ネイビー(見出し) |
| `--blue` | `#4FA9D8` | UBEブランドアクセント |
| `--blue-light` | `#E8F4FB` | カード背景 |
| `--cream` | `#FAFAF7` | ページ背景 |

タグの色分け:
- `tag-type` (オレンジ系) … MNC / SME / Startup など
- `tag-sector` (ブルー系) … Agriculture / Financial Services など
- `tag-tech` (パープル系) … AI / FinTech / Robotics など
- `tag-duration` (グリーン系) … 所要時間

フォント:
- Noto Sans JP(本文・見出し)
- Outfit(数字・英語ラベル)

## 翻訳ポリシー

- 企業名・固有名詞は英語のまま保持(例: `Wateroam`, `ROAMfilter Plus`)
- 必要に応じて日本語の補足を `(...)` で付与 → 全角括弧
- 一般用語は日本語化(例: SME → 中小企業、Hours → 時間)
- 全角記号(`：`、`（）`)を使用

## 編集時の注意

- **写真は未使用**: 元PDFから画像抽出ができなかったため、絵文字+カラータグで構成
- **翻訳の編集**: `_translations.py` を編集 → `python3 build.py` で再生成
- **デザインの変更**: `build.py` 内のCSS/HTMLテンプレートを編集

## ユーザーへの返答スタイル

- 日本語で
- 短く、ポイントを箇条書きで
- 技術用語を使う場合は補足を入れる
- コマンドラインの操作はステップ1, 2, 3... で番号付きに

## 元PDFの場所

`~/Downloads/UBE Services Deck 2025.pdf`(19MB、81ページ)
