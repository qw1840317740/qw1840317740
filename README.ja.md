<p align="right"><sub><a href="README.md">English</a> · <b>日本語</b> · <a href="README.zh.md">简体中文</a></sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/hero-dark.png">
  <img src="profile/hero-light.png" alt="ISLANDO、フルスタックエンジニア。実在する Solana のブロックをブラウザで分解する Lockstep と、運営中の越境 EC サイト。">
</picture>

EC サイト、受注・仕入れ管理、社内の業務自動化など、業務システムをデータベースから本番運用まで作っています。

<br>

**01 · 越境 EC サイト**<br>
3 言語対応の運営中ストアです。Vue 3 のフロントエンドから Java のバックエンド、AWS での運用まで、開発は私一人で担当しています。連続する 2 つの 14 日間で、注文に占める支払完了の割合が 28.0% から 43.4% に上がりました。[事例を見る →](portfolio/commerce/README.ja.md)

**02 · Lockstep**<br>
実在する Solana のブロックを 1 つ、ブラウザの中で分解して見せます。WebAssembly にした Rust のコアが 1,695 件の取引を読み解いてすべての署名を検証し、同じアカウントを奪い合った取引を割り出して、1 本から無制限までのスレッドでブロックを再生します。描画は 3D ライブラリを使わない WebGL2 です。無制限なら 1 本より 6.6 倍速く終わり、19 件が順番待ちする連鎖が上限を決めています。AI コーディングツールを大いに使って作りました。<!-- live link --> デモ：公開準備中

**03 · 決済の同時実行ラボ**<br>
同じ決済を 24 本の接続で同時に確定しても、台帳に書かれるのは 1 行だけ。処理中に落ちても正しく復旧します。架空のデータで CI 上で動きます。[結果を見る →](engineering-lab/README.md)

<br>

<sub>Vue · React · Next.js · Java · Node.js · Rust · MySQL · PostgreSQL · AWS<br>
AI コーディングエージェントを毎日使い、書かれたコードをレビューし、テストして本番に出しています。そのために作った小さなツール：<a href="https://github.com/qw1840317740/whiplash">Whiplash</a> · <a href="https://github.com/qw1840317740/branch-map">Branch Map</a></sub>
