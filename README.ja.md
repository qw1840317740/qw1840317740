# ISLANDO

フルスタックエンジニア。EC サイト、受注・仕入れ管理、社内の業務自動化など、業務システムをデータベースから本番運用まで作っています。

[English](README.md) · **日本語** · [简体中文](README.zh.md)

<br>

### 越境 EC サイト

[![運営中のストアのトップ画面（テストアカウントで表示）](profile/store.png)](portfolio/commerce/README.ja.md)

3 言語対応の運営中ストアです。決済、重量に応じた国際送料、商品ごとのアフターサポート、未発送の注文をまとめて仕入れる管理画面を備えています。Vue 3 のフロントエンドから Java のバックエンド、AWS での運用まで、開発は私一人で担当しています。

2026 年 11〜12 月の連続する 2 つの 14 日間で、注文に占める支払完了の割合が 28.0% から 43.4% に上がりました。[事例を見る →](portfolio/commerce/README.ja.md)

### Minato

[![Minato：有田焼の海外取引先を探すマップ](profile/minato.jpg)](https://minato-porcelain.grittyhero4096.chatgpt.site)

日本の中小メーカーが海外の取引先を探し、英文提案を承認するためのオープンソースのツールです。一つの Rust のコアが、Axum と SQLite のサーバー版と、オフラインで動く WebAssembly 版の両方で動きます。

[ログイン不要のデモ →](https://minato-porcelain.grittyhero4096.chatgpt.site) · [ソースコード](https://github.com/qw1840317740/minato)

### 決済の同時実行ラボ

[![ラボのレポート：一つの決済を二つのワーカーが処理](profile/payment-lab.png)](engineering-lab/README.md)

二つの Java プロセスが、24 本の MySQL 接続で同じ決済を同時に確定します。台帳に書かれるのは 1 行だけで、残り 23 回は安全に再実行として処理され、処理中に落ちても正しく復旧します。架空のデータで CI 上で動きます。

[ソースと結果 →](engineering-lab/README.md)

<br>

**技術** · TypeScript · Vue · React · Next.js · Java · Node.js · Rust · MySQL · PostgreSQL · Redis · Docker · AWS · Google Cloud

AI コーディングエージェントを毎日使い、書かれたコードをレビューし、テストして本番に出しています。そのために作った小さなツール：[Whiplash](https://github.com/qw1840317740/whiplash)、[Branch Map](https://github.com/qw1840317740/branch-map)。
