# ISLANDO · フルスタック Web 開発・AI プロダクト開発

[简体中文](README.md) · **日本語** · [English](README.en.md)　·　**[実績紹介 PDF（1 ページ）](portfolio/ISLANDO-ja.pdf)**

EC、3D カスタマイズ、多言語の見積依頼サイトを要件定義から実装、運用保守まで担当しています。受注管理画面や AI 営業支援ツールも開発しています。

**AI を活用したクラウド構築・運用**　Google Cloud と AWS で、サーバー設定、デプロイ、障害調査に AI を活用しています。DNS・HTTPS・CDN の設定や、クラウドの AI サービスを使ったコンテンツ処理も担当しています。

## 越境ECの開発・運用 ｜ 3言語のストアから仕入れ・出荷まで

`Vue 3 · Java 17 · MySQL · Redis · Docker · AWS Lightsail`

運営中の越境ECで、ストアの開発、Java バックエンドの拡張、AWS での運用を一人で担当しています。購入者は簡体字・繁体字・英語で商品を選び、配送状況の確認や購入後の問い合わせができます。運営側は商品別に必要数をまとめて仕入れ、梱包時には注文別に照合できます。

**[ストア・仕入れ画面・業務フロー・動作検証](portfolio/commerce/README.ja.md)** · [事例 PDF](portfolio/commerce/ec-case-ja.pdf)

[![架空の商品とテスト注文を使ったストア、仕入れ、注文確認、問い合わせの画面](portfolio/commerce/overview-ja.png)](portfolio/commerce/README.ja.md)

### [Engineering Lab · 同じ決済を 24 回同時に処理すると、入金は何件記録されるか](engineering-lab/README.md)

Java と MySQL を使った独立実験で、2 つの JVM から 24 接続で同じ入金を処理しました。入金記録と送信待ちイベントは各 1 件でした。プロセス停止後の再試行、バックアップ復元、インデックスの効果も検証しました。すべてテスト用に生成したデータです。

[GitHub Actions の再実行結果](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [ローカル計測レポート](engineering-lab/reports/preview.png)

## [Minato](https://github.com/qw1840317740/minato) · 中小企業向け海外営業ワークスペース

`Rust · Axum · SQLite · WebAssembly`

有田焼と八女抹茶を題材に、海外の候補企業の選定、原文確認、英文提案の承認、担当者への引き継ぎまで試せます。Axum サーバーとオフライン版で Rust の業務ロジックを共有しています。未確認の納期を入力した際の承認制御も再現できます。

**[デモを試す（ログイン不要）](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [オフラインデモ ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [ソースコード](https://github.com/qw1840317740/minato) · [営業シート PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [Rust テスト 18 件](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 中小企業向け海外営業ワークスペース](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

## Web サイト・業務システム

_事例は匿名化しています。機能テストはローカルで模擬データと代替サービスを使用し、デプロイ時間は GitHub Actions の実行履歴から集計しました。_

### 3D 製品カスタマイズ・見積依頼

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

素材の選択やロゴの配置を実装し、3D 描画に依存せずに選択内容を見積依頼に反映できるようにしました。

GitHub Actions で事前レンダリングと Firebase Hosting への公開を自動化しました。ハッシュで転送対象を絞り、手作業での照合と選別を省き、転送漏れや取り違えのリスクを抑えました。

> **ブラウザ検証**　Chromium で WebGL を有効・無効にして確認しました。どちらでも形状と数量の変更が見積依頼の下書きに反映されました。

> **デプロイ実績**　2026 年 12 月 14 日時点で、同サイトのメインブランチへの push による直近 20 回のうち 19 回が成功。成功ジョブの実行時間の中央値は 93 秒です（待機時間を除く）。

### EC サイト・受注管理

`Next.js · TypeScript · React`

商品検索、お気に入り、購入手続き、受注管理を実装しました。カートに古い価格が残る場合に備え、注文時にサーバーで単価を再取得し、数量、送料、税額、割引から合計額を計算します。

> **注文 API・6 件合格**　カートの単価が 900、最新単価が 1,200 の場合、2 点の小計は 2,400 になりました。空のカート、存在しない商品、未ログイン、未認証の各ケースでは注文が保存されませんでした。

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

| [Branch Map](https://github.com/qw1840317740/branch-map) · ライブプレビュー | [Whiplash](https://github.com/qw1840317740/whiplash) · ローカルテスト結果 |
| :--- | :--- |
| ![サンプルデータによる見積業務の検討例](portfolio/branch-map.png) | ![テスト 43 件合格と Stop イベントの模擬実行](portfolio/whiplash.png) |
| サンプルデータによる見積業務の検討例 · [実装と再現手順](verification/) | テスト 43 件合格と Stop イベントの模擬実行 · [テスト実行手順](verification/whiplash.md) |

### [Branch Map](https://github.com/qw1840317740/branch-map)

Python と JavaScript で議論の分岐図をリアルタイムに表示します。変更がなければ HTTP 304 を返し、変更時には新しい画像を作成します。不正な接続を指定しても直前のプレビューは残ります。

[3 件の検証を再現](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [ブラウザ側の実装](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [描画と HTTP サーバー](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [使用例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

Claude Code と Codex 向けにタスクの完了を検証するツールを開発しました。別セッションの作業を中断しないよう、ツール説明の自動表示と実際の呼び出しを区別する回帰テストを設けました。

[セッション判定](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回帰テスト](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI 履歴](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
