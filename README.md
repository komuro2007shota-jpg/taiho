# 元祖塩ホルモン大豊

静的 HTML / CSS のサイト制作案です。店名・住所・営業時間・定休日は提供された店舗情報を掲載しています。提供された店内写真からメニューの一部と税込価格、電話番号を掲載しています。ロゴは assets/taiho-logo.jpg に原画像のまま保存し、サイト上部のヘッダーとフッターに使用しています。元のメニュー写真は未保存です。

## ローカル起動

```sh
cd /workspace/taiho
python3 -m http.server 8000 --bind 127.0.0.1
```

`index.html` に内容、`style.css` にデザインを記載しています。ビルドや追加依存関係は不要です。Google Fonts が利用できない場合はシステムのセリフ体で表示します。

## ニュースの更新

GitHub で `news.js` を開き、鉛筆アイコンから編集します。`window.TAIHO_NEWS = [` と `];` の間に、次の形式で投稿を追加して Commit changes で保存してください。

```js
{ date: "2026-10-12", title: "お知らせのタイトル", body: "本文の1行目\n本文の2行目" },
```

日付は `YYYY-MM-DD`、タイトルと本文は引用符で囲み、投稿の末尾にカンマを付けます。新しい日付順に自動表示します。削除はその投稿を取り除きます。最初の記事として2026年10月12日付の公式ホームページ開設のお知らせを掲載しています。GitHub Pages が有効な場合、保存後のデプロイ完了でサイトへ反映されます。予約投稿機能はなく、登録した投稿はすべて表示されます。

確認用HTMLとバックアップの再生成：`python3 scripts/preview.py`。ブラウザ用サーバーは引き続き README の起動手順を使用します。

## 日本語・英語切り替え

右上の日本語 / English プルダウンで切り替えます。選択はブラウザに保存します。ロゴ画像は元の日本語のままです。翻訳は translations.js に記載しています。ニュースには任意で title_en と body_en を追加します。英訳未登録のニュースは日本語で表示します。

ロリポップへは index.html、style.css、news.js、news-view.js、translations.js、language.js と assets フォルダを同じ公開フォルダへアップロードしてください。

中国語（簡体字）も言語プルダウンから選択できます。翻訳は translations.js の TAIHO_TRANSLATIONS_ZH、ニュースの中国語は title_zh / body_zh に記載します。未翻訳の記事は日本語で表示します。

## ロリポップへの自動公開

公開フォルダをバックアップしてから設定します。GitHub の Settings → Secrets and variables → Actions → Secrets に次の Repository secrets を登録してください。

- FTP_HOST はロリポップのアカウント情報にある FTPS サーバー名（ホスト名のみ）
- FTP_USER は FTP アカウント
- FTP_PASSWORD は FTP パスワード
- FTP_DIR は taiho1129.com の index.html がある FTP 上のパス（ルートの場合は /）

Actions → Lolipop → Run workflow で main を選び、チェックなしで差分を確認します。サーバーだけで編集したニュースなどは公開前に GitHub に取り込んでください。次にチェックを入れて実行し、サイトの表示を確認します。Variables タブで Repository variable の LOLIPOP_AUTO を true にすると、以後 main の公開ファイル更新時に最新版を同期します。停止は false に変更します。

明示的 FTPS（21番、証明書検証あり）を使用します。接続拒否時はロリポップの海外アクセス制限、FTP アクセス制限を確認してください。公開先の assets などのフォルダは事前に作成してください。GitHub と内容が異なる対象ファイルをすべて上書きします。削除は同期しません。途中失敗時は原因を解消して再実行してください。以前の版に戻すには該当変更を main で revert します。
