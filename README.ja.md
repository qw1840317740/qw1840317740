![ISLANDO · フルスタック Web・業務システム開発](portfolio/hero-ja.png)

[English](README.md) · **日本語** · [简体中文](README.zh.md)　|　**[実績紹介 PDF（1 ページ）](portfolio/ISLANDO-ja.pdf)** · **[越境EC 事例 PDF（3 ページ）](portfolio/commerce/ec-case-ja.pdf)** · **[Minato 公開デモ](https://minato-porcelain.grittyhero4096.chatgpt.site)**

EC、3D カスタマイズ、多言語の見積依頼サイトや営業支援ツールを、要件定義からフロントエンド・バックエンド実装、本番運用まで担当しています。AWS と Google Cloud でのサーバー構築、Docker デプロイ、DNS・HTTPS・CDN の設定や保守も行っています。対応言語：英語・日本語・中国語（`UTC+9`）。

## 越境ECの開発・運用 ｜ 3言語のストアから仕入れ・出荷まで

`Vue 3 · Java 17 · MySQL · Redis · Docker · Caddy · AWS Lightsail`

運営中の越境ECで、ストア画面の開発、Yudao ベースの Java バックエンド拡張、AWS での運用を一人で担当しています。購入者は簡体字・繁体字・英語で商品を選び、重量に応じた国際送料の確認、配送追跡、購入後のサポート申請ができます。運営側は複数注文の必要数を商品別にまとめて仕入れ、梱包時には注文別の内訳で照合できます。

**[ストア・仕入れ画面・構成の詳細](portfolio/commerce/README.ja.md)** · **[詳細事例 PDF（日本語・3ページ）](portfolio/commerce/ec-case-ja.pdf)** · [English PDF](portfolio/commerce/ec-case-en.pdf) · [中文 PDF](portfolio/commerce/ec-case-zh.pdf)

[![架空の商品とテスト注文を使ったストア、仕入れ、注文確認、問い合わせの画面](portfolio/commerce/overview-ja.png)](portfolio/commerce/README.ja.md)

2026 年 11 月 16〜29 日と 11 月 30 日〜12 月 13 日の各 14 日間（12 月 14 日正午 JST 時点の本番週次集計）を比較すると、注文件数は **112% 増**、新規会員登録は **65.5% 増**、決済済み注文の割合は **28.0% から 43.4%** に推移しました（返金分・未決済試行分を含む集計であり、特定施策への因果帰属は行っていません）。

### [Engineering Lab · 同じ決済を 24 回同時に処理すると、入金は何件記録されるか](engineering-lab/README.md)

`Java 21 · MySQL 8 · JDBC · Python · GitHub Actions`

本番コードや顧客データを開示せずに決済の排他制御や復旧手順を確認できるよう、テスト生成データを使った独立実験を Java と MySQL で作成しました。

[![2つの JVM による決済の競合と、5万件商品テーブルでのインデックス比較](engineering-lab/reports/preview.png)](engineering-lab/README.md)

| 確認項目 | 実装と検証結果 |
| :--- | :--- |
| なぜ JVM 内のロックを使わないのか | 決済通知と画面からの照会は別プロセスに同時に届く場合があります。[`Payment.java`](engineering-lab/src/Payment.java) で注文行をロック（`FOR UPDATE`）し、[`schema.sql`](engineering-lab/src/schema.sql) の取引番号・注文番号の一意制約のもとで台帳・注文状態・送信待ちイベントを同一トランザクションで記録。2 JVM・24 接続の同時実行で**入金 1 件・イベント 1 件・重複判定 23 件**となりました。 |
| コミット前にプロセスが停止したら | 台帳行の挿入直後に JVM を強制終了しても、別接続から見た確定件数は **0 件**のままで、再試行により 1 件だけ記録されます。金額・通貨の不一致やキャンセル後の入金は注文状態を変えずに確認待ちテーブルへ記録します。 |
| P95 `-59.2%` はキャッシュ効果か | 商品 5 万件のカテゴリ別新着取得は `(category, id)` インデックス追加で P95 が **70.732 ms から 28.875 ms** に短縮。稼働中の同じプロセスでインデックスを削除して再計測すると **65.236 ms** に戻り、全 7,720 回の HTTP 応答で内容一致を確認しました。 |

[実験コードと再現手順](engineering-lab/README.md) · [設計判断と検証範囲](engineering-lab/docs/engineering.md) · [GitHub Actions 再実行結果](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [監査スクリプトの異常系テスト](engineering-lab/tools/test_audit.py)

## [Minato](https://github.com/qw1840317740/minato) · 中小企業向け海外営業ワークスペース

`Rust · Axum · SQLite · WebAssembly · Canvas`

有田焼と八女抹茶を題材に、海外候補企業の選定、根拠原文の確認、英文提案の承認、担当者への引き継ぎ（営業シート PDF / CSV）までを試せるワークスペースです。Axum + SQLite サーバー版と、ブラウザだけで動くオフライン版で同じ Rust の業務ロジックを共有しています。

**[デモを試す（ログイン不要）](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [オフライン版 ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [ソースコード](https://github.com/qw1840317740/minato) · [営業シート PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [Rust テスト 18 件](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 中小企業向け海外営業ワークスペース](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

提案文に `We ship within three days.` のような裏付けのない納期を追記すると、承認チェックが検出して承認を止めます。営業連絡を断る記載がある企業（適合度 82 点の *Halcyon Goods* など）は下書き作成自体を無効にしています。SQLite のリビジョン照合（`HTTP 409`）と `Web Locks API` により、別タブで保留にした案件の古い営業シート印刷も防ぎます。

## Web サイト・業務システム

_以下のクライアント案件は匿名化しています。機能確認はローカルの模擬データと代替サービスで行い、デプロイ時間は GitHub Actions の実行履歴から集計しました。_

### 3D 製品カスタマイズ・見積依頼

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

![3D 描画と選択状態の分離およびファイルハッシュ差分デプロイ構成](portfolio/systems-ja.png)

素材の切り替えやアップロードしたロゴの配置を実装し、見積下書きは 3D 描画とは別の選択状態データから生成するようにしました。Chromium で WebGL を有効・無効の両方にして確認し、どちらでも形状と数量の変更が見積下書きに反映されます。GitHub Actions で事前レンダリングとハッシュ差分アップロードを自動化し、2026 年 12 月 14 日時点でメインブランチへの直近 20 回の push のうち **19 回が成功**、実行時間の中央値は **93 秒**（待機時間を除く）でした。

### EC・業務管理システム

| プロジェクト | 技術構成 | 実装内容とローカル検証 |
| :--- | :--- | :--- |
| **EC サイト・受注管理** | `Next.js · TypeScript · React` | 商品検索、お気に入り、決済手続き、受注管理を実装。カートの古い単価を防ぐため注文時にサーバーで最新単価を再取得します（カート 900・最新 1,200×2 点で小計 2,400 を確認。空カートや未認証での保存拒否を含め **注文 API 6 件合格**）。 |
| **法人向け卸売サイト** | `Node.js · JavaScript · PostgreSQL` | ブランド別カタログ、お気に入り、一括見積依頼を実装。受付画面と担当者通知メールで同じ受付番号を共有し、メール送信失敗時のロールバックや不正メール時の呼び出し抑止など **見積 API 3 件合格**。 |
| **多言語の自動車購入支援サイト** | `Next.js · next-intl · Prisma · Zod` | `next-intl` で多言語化し、購入条件を `Zod` で検証して `Prisma` で保存。担当者はメール通知を受け、管理画面で見積提示と確認状況を追跡できます。 |
| **営業リサーチ・提案起案ツール** | `Next.js · TypeScript · PostgreSQL · LLM API` | 見込み客の検索、サイト情報の整理、適合度評価、メール起案と修正指示を一つの画面にまとめ、最終確認と送信判断は担当者が行う構成にしました。 |

## 公開コードで確認できる開発ツール

| [Branch Map](https://github.com/qw1840317740/branch-map) · ライブプレビュー | [Whiplash](https://github.com/qw1840317740/whiplash) · ローカルテスト結果 |
| :--- | :--- |
| ![サンプルデータによる見積業務の検討例](portfolio/branch-map.png) | ![テスト 43 件合格と Stop イベントの模擬実行](portfolio/whiplash.png) |
| サンプルデータによる見積業務の検討例 · [再現手順](verification/README.md) | テスト 43 件合格と模擬実行 · [テスト実行手順](verification/whiplash.md) |

* **[Branch Map](https://github.com/qw1840317740/branch-map)** (`Python · JavaScript · Graphviz`)：議論の分岐と合流をリアルタイムで描画するプレビューサーバーです。未変更時は `HTTP 304` を返し、不正な接続エラー時も直前の正常な PNG を保持します。[3 件の検証を再現](verification/README.md) · [ブラウザ側の実装](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [描画と HTTP サーバー](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138)
* **[Whiplash](https://github.com/qw1840317740/whiplash)** (`Python · 依存ゼロ · GitHub Actions`)：Claude Code と Codex 向けに、計画と検証コマンドが通るまで作業終了を止める Stop フックです。別セッションを妨げないよう、ツール説明の表示と実際の呼び出しを区別する回帰テストを設けています。[セッション判定](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回帰テスト](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI 履歴](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
