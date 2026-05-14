# UBE Services Deck 2025 (日本語版)

シンガポール拠点の体験プログラム会社 [UBE Singapore](https://www.ubesg.com) の「Plug & Play Programmes」カタログ(81ページPDF)を日本語化した単一HTMLファイル。

企業訪問 48件 + ハンズオン・ワークショップ 12件 + ガイド付きツアー 16件 = 合計76プログラム。

## ローカルで確認

```bash
node server.js
# → http://127.0.0.1:8767
```

もしくは `index.html` をブラウザに直接ドラッグ。

## デプロイ

GitHubにアップ → Vercelで Import → 完了(Wateroam版と同じ流れ)。

## ファイル構成

```
ube-services-jp/
├── index.html          # 本体(HTML + インラインCSS、141KB)
├── build.py            # _parsed.json + _translations.py → index.html
├── _translations.py    # 日本語翻訳データ(76件)
├── _parsed.json        # PDFから抽出した構造化データ
├── _raw.json           # PDFの生テキスト抽出
├── server.js           # ローカル開発サーバー(Node.js)
└── README.md
```

## 再生成

翻訳を編集する場合:

```bash
# 1. _translations.py を編集
# 2. ビルド
python3 build.py
# → index.html が再生成される
```

## ライセンス

社内利用。コンテンツは UBE Singapore に帰属します。
