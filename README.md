# AIニュースまとめ

AIニュースを毎日0時（JST）に更新する静的サイトです。

- 公開URL: https://ringoa1324-cpu.github.io/ai-news-matome/
- ホスティング: GitHub Pages（無料）
- 更新方法: `data/news.json` を新しい日付版に書き換え、`python3 build.py` を実行して push すると自動で再公開されます。

## 広告（Google AdSense）の有効化手順

1. 独自ドメインを取得する（AdSense審査は github.io のような無料サブドメインでは通りにくいため）。
2. このリポジトリを Cloudflare Pages（無料・商用利用可）へ接続し、独自ドメインを設定する。または GitHub Pages に独自ドメインを設定する。
3. AdSense にサイトを登録し、審査用コードの publisher ID（ca-pub-...）を取得する。
4. `build.py` の `ADSENSE_CLIENT` と `ADSENSE_SLOT` に値を入れて再ビルドする。
5. `ads.txt` のプレースホルダ行を、AdSense が指定する行に置き換える。
6. 審査通過後、広告枠に実際の広告が表示されます。

## 注意

- 要約は独自に作成し、必ず出典リンクを付けます。記事本文の転載はしません。
- 価格・提供範囲は発表時点の情報です。
