![ISLANDO · フルスタック Web 開発・AI プロダクト設計](portfolio/hero-ja.png)

<p align="center">
  <a href="README.md">English</a> · <strong>日本語</strong> · <a href="README.zh.md">简体中文</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="portfolio/ISLANDO-ja.pdf"><strong>実績サマリー PDF（1ページ）</strong></a> ·
  <a href="portfolio/commerce/ec-case-ja.pdf"><strong>越境EC 詳細事例 PDF（3ページ）</strong></a> ·
  <a href="https://minato-porcelain.grittyhero4096.chatgpt.site"><strong>Rust + WASM 公開デモ</strong></a>
</p>

<!-- Contact Bar: `PORTFOLIO_EMAIL=you@domain.com python3 tools/build_all.py` で連絡先を一括反映できます。 -->
> **稼働体制・言語対応** — **英語・日本語・中国語** の3言語で要件定義から設計・実装・クラウド運用まで一貫して担当（`UTC+9` / 非同期リモート開発に対応）。ご連絡・技術確認は [GitHub (@qw1840317740)](https://github.com/qw1840317740) より受け付けています。

---

## 01 · 本番稼働システムと並列トランザクション検証

### 運営中の越境EC ｜ 3言語ストアから仕入れ・出荷管理まで
`Vue 3 · Java 17 (Yudao / Spring) · MySQL · Redis · Docker · Caddy · AWS Lightsail`

稼働中の越境ECにおいて、フロントエンド開発、Java バックエンドの機能拡張、AWS 上のインフラ構築・保守を単独で担当しています。購入者は**簡体字・繁体字・英語**で商品を選び、重量別の国際送料計算、配送追跡、商品単位のサポート申請を行えます。運営側には**複数注文をまたいだ商品別の仕入れ集計**と、**梱包時の注文別内訳照合**を両立する管理画面を構築しました。

**[ストア・仕入れ画面・設計判断の詳細を見る](portfolio/commerce/README.ja.md)** · **[詳細事例 PDF（日本語・3ページ）](portfolio/commerce/ec-case-ja.pdf)** · [English PDF](portfolio/commerce/ec-case-en.pdf) · [中文 PDF](portfolio/commerce/ec-case-zh.pdf)

[![架空の商品とテスト注文で再現したストア、仕入れ集計、注文確認、サポート画面](portfolio/commerce/overview-ja.png)](portfolio/commerce/README.ja.md)

* **本番データの推移**（2026年12月14日正午 JST 時点の週次集計）：11月16〜29日と11月30〜12月13日の各14日間を比較し、注文件数 **+112%**、新規会員登録 **+65.5%**、決済完了注文の割合は **28.0% → 43.4%**（+15.4pt）に推移（返金分や決済未試行分を含む実績値であり、単一施策への過度な因果帰属は行っていません）。
* **非同期競合と障害への配慮**：再見積リクエストに連番を付与して古い応答の上書きを防止し、仕入れ進捗の保存失敗時はサーバーの最新状態を再取得して不整合を防ぎます。

### [Engineering Lab · 2つの JVM から 24 接続で同じ決済を同時に確定するとどうなるか？](engineering-lab/README.md)
`Java 21 · MySQL 8 · JDBC トランザクション · Python 監査スイート · GitHub Actions CI`

本番コードや顧客データを開示せずに設計判断を第三者が検証できるよう、合成データを用いた独立実験環境を構築し、GitHub Actions 上でも再現可能にしました。

[![2 JVM 並列決済レースと 5万件商品カタログのインデックス比較レポート](engineering-lab/reports/preview.png)](engineering-lab/README.md)

| 検証テーマ | 設計判断と再現可能な検証結果 |
| :--- | :--- |
| **なぜ JVM 内の排他ロックに頼らないのか？** | 決済 Webhook と画面からの照会は別プロセスに同時到達し得ます。[`Payment.java`](engineering-lab/src/Payment.java) で注文行ロック（`FOR UPDATE`）と二重の一意制約（[`schema.sql`](engineering-lab/src/schema.sql)）を組み合わせ、入金台帳・注文状態・Outbox イベントを同一トランザクションで更新。2 JVM・24 接続の同時実行で**入金 1 件・イベント 1 件・重複判定 23 件**を保証しました。 |
| **トランザクション途中のプロセス強制終了** | 台帳挿入直後に JVM を強制停止しても、別接続からの確定件数は **0 件**（完全ロールバック）。再試行で各 **1 件**に収束します。金額・通貨不一致やキャンセル後入金は注文状態を変えず `review` テーブルへ隔離します。 |
| **P95 遅延 `-59.2%` はキャッシュ効果ではないか？** | 商品 5 万件のカテゴリ別新着取得は `(category, id)` カバリングインデックス追加で P95 **70.732 ms → 28.875 ms** に短縮。同じ稼働中プロセスからインデックスを削除して再計測すると **65.236 ms** に戻り、ウォームアップ要因ではないことを **7,720 リクエスト**で確認しました。 |

**[実験コードと再現手順](engineering-lab/README.md)** · **[設計境界と AI 利用記録](engineering-lab/docs/engineering.md)** · **[GitHub Actions 実行ログ](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620)** · **[監査スクリプトの異常系テスト](engineering-lab/tools/test_audit.py)**

---

## 02 · 公開プロダクト — [Minato](https://github.com/qw1840317740/minato)（海外営業ワークスペース）
`Rust · Axum · SQLite · WebAssembly · HTML5 Canvas 球面投影`

日本の中小企業（有田焼・八女抹茶を題材）が海外バイヤー候補を選定し、根拠原文を確認したうえで英文提案を承認・引き継ぎするためのワークスペースです。**Axum + SQLite サーバー版**と**インストール不要のブラウザ完結 WASM 版**で同一の Rust ドメインロジックを共有しています。

**[公開デモを試す（ログイン不要）](https://minato-porcelain.grittyhero4096.chatgpt.site)** · **[ソースコード](https://github.com/qw1840317740/minato)** · **[オフライン単一ファイル版 (ZIP)](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · **[営業引き継ぎシート PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf)** · **[Rust 統合テスト 18 件](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)**

[![Minato · 有田焼の絵皿に描かれた球面市場マップと折り鶴アニメーション](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

* **生成テキストに対する決定論的ガードレール**：テンプレート作成・OpenAI `gpt-4.1-mini` 生成のいずれでも、Rust 側の承認ルールが裏付けのない納期・価格表現（例：`We ship within three days.` の追記）を検出して承認をブロックします。営業辞退の記載がある企業（例：適合度 82 点の *Halcyon Goods*）は下書き作成自体を停止します。
* **複数タブ間の競合制御**：サーバー版の SQLite リビジョン照合（`HTTP 409`）およびオフライン版の `Web Locks API` により、別タブで保留に変更された案件の古い営業シート印刷を防止します。
* **絵皿の球面地図と ECB 為替試算**：Natural Earth 陸地データの大圏航路投影、折り目軸で羽ばたく 3D 折り鶴（視差効果軽減設定を尊重）、Frankfurter v2 経由の ECB 参考レート換算を実装しています。

---

## 03 · 3D Web グラフィックスと業務トランザクションシステム

_クライアント案件は匿名化しています。境界条件はローカルの模擬サービスと契約テストで検証し、デプロイ実績は GitHub Actions の実行ログから集計しています。_

![3D カスタマイザの描画分離構成と Next.js / TypeScript / Node.js / PostgreSQL 業務システムの検証結果](portfolio/systems-ja.png)

* **3D 描画と見積状態の分離設計（`Three.js · WebGL · Firebase Hosting`）**：素材選択やロゴ配置の正規化状態を WebGL 描画ループから切り離し、Chromium で WebGL **有効・無効の双方**で見積下書きが正確に更新されることを確認。ハッシュ差分による自動事前レンダリング配信で**直近 20 回中 19 回成功・中央値 93 秒**を達成。
* **サーバー権威の業務契約検証（`Next.js · TypeScript · Node.js · PostgreSQL · Prisma · Zod`）**：カート旧単価を排除する注文時サーバー再計算（**6/6 合格**）、メール送信拒否時に DB ロールバックを行う法人一括見積（**3/3 合格**）、Zod + Prisma による多言語自動車査定受付、担当者承認必須の AI 営業支援ツールを構築。

---

## 04 · AI エージェント制御基盤と開発ポリシー

![Branch Map の HTTP 304 ライブプレビューと Whiplash の 43 件テスト合格レポート](portfolio/ai-tooling-ja.png)

| 公開リポジトリ | 技術的な焦点と検証コード |
| :--- | :--- |
| **[Branch Map](https://github.com/qw1840317740/branch-map)**<br>`Python · JavaScript · Graphviz` | **Codex 向け議論分岐・合流ライブキャンバス**：複数案の比較・新証拠の影響範囲・合流条件を1枚の図で維持。`ETag` による条件付き取得で未変更時は `HTTP 304` を返し、不正なエッジ指定時も直前の正常な PNG を保護します。<br>[3 件の統合検証を再現](verification/README.md) · [ブラウザ側ポーリング](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [描画・HTTP サーバー](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [見積業務の検討例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md) |
| **[Whiplash](https://github.com/qw1840317740/whiplash)**<br>`Python · 外部依存ゼロ · CI` | **Claude Code & Codex 向け完了検証フック**：計画と検証コマンドが通るまでエージェントの途中終了を抑止。ツール説明の自動表示と実際の呼び出しを区別する回帰テストにより、別セッションへの誤介入を防ぎます。<br>[43 件のテストを実行](verification/whiplash.md) · [セッション帰属判定](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回帰テスト](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [GitHub Actions CI](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml) |

### 本番開発における AI 活用と品質統制
1. **確率的モデルを決定論的ガードレールで囲む**：台帳記帳、価格再計算、提案承認ブロック、エージェント終了判定は DB 制約・型スキーマ・状態機械で強制し、プロンプト任せにしません。
2. **主張ではなく再現可能なテストで示す**：プロセス間決済競合、応答順序の逆転、WebGL 無効環境、フックの誤発火など、重要な境界条件はすべて再実行可能な検証コードと CI で裏付けています。
