# ISLANDO · フルスタック Web 開発・AI プロダクト開発

[简体中文](README.md) · **日本語** · [English](README.en.md)　·　**[実績紹介 PDF（1 ページ）](portfolio/ISLANDO-ja.pdf)**

EC サイト、3D カスタマイズ、多言語の見積依頼サイトに加え、受注管理画面や AI 営業支援ツールを開発しています。要件整理、画面設計、API とデータ処理の実装からデプロイ、運用保守までを担当し、複数のサイトが現在も稼働しています。

| [Branch Map](https://github.com/qw1840317740/branch-map) · ライブプレビュー | [Whiplash](https://github.com/qw1840317740/whiplash) · ローカルテスト結果 |
| :--- | :--- |
| ![サンプルデータによる見積業務の検討例](portfolio/branch-map.png) | ![テスト 43 件合格と Stop イベントの模擬実行](portfolio/whiplash.png) |
| サンプルデータによる見積業務の検討例 · [実装と再現手順](verification/) | テスト 43 件合格と Stop イベントの模擬実行 · [テスト実行手順](verification/whiplash.md) |

## Web サイト・業務システム

_事例は匿名化しています。検証には架空のデータを使い、データベース、メール送信、注文保存はテスト用の代替処理に置き換えました。_

### EC サイト・受注管理

`Next.js · TypeScript · React`

商品検索、お気に入り、購入手続き、受注管理を実装しました。カートに古い価格が残る場合に備え、注文時にサーバーで単価を再取得し、数量、送料、税額、割引から合計額を計算します。

> **注文 API・6 件合格**　カートの単価が 900、最新単価が 1,200 の場合、2 点の小計は 2,400 になりました。空のカート、存在しない商品、未ログイン、未認証の各ケースでは注文が保存されませんでした。

### 3D 製品カスタマイズ・見積依頼

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

素材の選択やロゴのアップロード、モデル上での位置調整を実装しました。選択内容を描画処理から切り離して見積依頼に反映し、GitHub Actions でデプロイを自動化しました。

> **ブラウザ検証**　Chromium で WebGL を有効・無効にして確認しました。どちらでも形状と数量の変更が見積依頼の下書きに反映されました。

### 法人向け卸売サイト

`JavaScript · Node.js · PostgreSQL`

ブランド別カタログ、お気に入り、一括見積依頼を実装しました。顧客の受付画面と担当者への通知メールを同じ受付番号で照合できます。

> **見積依頼 API・3 件合格**　正常時は受付番号が一致し、メール送信が拒否された場合はロールバックを要求してエラーを返しました。メールアドレスの形式が不正な場合は DB とメール API を呼び出しません。

### 多言語対応の自動車購入支援サイト

`Next.js · next-intl · Prisma · Zod`

next-intl で画面を多言語化し、購入条件を Zod で検証して Prisma で保存します。担当者はメールで通知を受け、管理画面で見積提示や確認の状況を把握できます。

### AI 営業支援ツール

`Next.js · TypeScript · PostgreSQL · LLM API`

見込み客の検索、サイト情報の整理、適合度の評価、メールの起案を一つのツールにまとめました。担当者は修正を指示し、内容を確認して送信を判断できます。

## 公開コードで確認できる開発事例

### [Branch Map](https://github.com/qw1840317740/branch-map)

Python と JavaScript で議論の分岐図をリアルタイムに表示します。変更がなければ HTTP 304 を返し、変更時には新しい画像を作成します。不正な接続を指定しても直前のプレビューは残ります。

[3 件の検証を再現](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [ブラウザ側の実装](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [描画と HTTP サーバー](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [使用例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

Claude Code と Codex 向けにタスクの完了を検証するツールを開発しました。別セッションの作業を中断しないよう、ツール説明の自動表示と実際の呼び出しを区別する回帰テストを設けました。

[セッション判定](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回帰テスト](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI 履歴](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
