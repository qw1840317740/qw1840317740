# 樊 仕駿（ハン シシュン / FAN SHIJUN）· AI エージェントで業務システムを作る開発者

[简体中文](README.md) · **日本語** · [English](README.en.md)　·　**[職務経歴書](resume/RESUME.ja.md)** · [実績紹介 PDF（1 ページ）](portfolio/ISLANDO-ja.pdf)

埼玉在住 · 中文 / 日本語 / English · 専門学校 国際情報学科 卒業（専門士）· 現在は埼玉の企業で AI 活用、Web、ERP、業務自動化を担当（中古車・B2B 事業）

業務の課題を、動いて検証できるシステムにします。要件と完了条件を決め、AI コーディングエージェント（Codex、Claude Code）に実装させ、テストと実データで確かめてから運用に乗せます。EC、見積依頼、受注管理、AI 営業支援を開発・運用してきました。個人では、オンチェーン市場データの意思決定支援システム MemeScope と、香水パッケージ事業 Qarura を立ち上げています。

**AI を活用したクラウド構築・運用**　Google Cloud と AWS で、サーバー設定、デプロイ、障害調査に AI を活用しています。DNS・HTTPS・CDN の設定や、クラウドの AI サービスを使ったコンテンツ処理も担当しています。

## 進め方

1. **仕様と完了条件を先に書く**　何ができれば完了か、どの数字を証拠にするかを決めてから着手します。
2. **実装はエージェント、判断は自分**　エージェントが書いたコードは、テスト、実データ、ログで確認してから採用します。確認できないことは「未確認」と記録します。
3. **判断を残す**　MemeScope では方針変更を決定記録に追記し、別のエージェントや別の PC からでも作業を引き継げるようにしています。[Whiplash](https://github.com/qw1840317740/whiplash) はこの進め方のために作った完了確認ツールです。

## MemeScope · オンチェーン市場データの意思決定支援システム（個人開発・コード非公開）

`Python 3.12 · Node.js · SQLite · systemd · nginx · Solana · Jupiter API`

Solana 上のウォレットの売買を追跡し、追随戦略を模擬口座で検証するシステムです。**実際の取引への署名や送信は行いません。** 設計と方針決定は私が担当し、実装の大部分は AI コーディングエージェントが書いています。

- **運用**　Python のサーバーと Node.js の取引解析サービスを VPS 上で systemd と nginx により運用しています。定期レポートと通知もサーバー側のタイマーで動かしています。
- **価格を推測しない**　取引の解析にはオープンソースの solana-dex-parser を使い、まず既存の解析と並行して比較しました。解析できない取引は価格を推測せず、未解析として記録します。
- **外部 API の制御**　売却見積の取得を一つのキューにまとめ、提供元の上限の 80% に抑えて優先順位をつけました。
- **検証してから切り替える**　戦略の変更は、期間外のデータでの検証と既存方式との比較を経て、人が承認してから切り替えるルールにしています。
- **テスト**　2026 年 11 月 5 日時点で、VPS 上の全テスト 944 件が合格しました。

## [Qarura](https://qarurapack.com/) · GCC 向け香水パッケージ事業（個人事業）

`Three.js · WebGL · GitHub Actions · Firebase Hosting · 英語 / アラビア語`

UAE やサウジアラビアなど湾岸諸国の小規模な香水ブランドに、ボトルと化粧箱のオリジナルセットを 100 セットから提供する事業です。サイト制作から集客まで一人で進めています。

- **3D スタジオ**　ブランドがロゴをアップロードし、ボトルと箱の上で位置を調整して確認できます。見積依頼の下書きは選択内容から作られ、3D 描画には依存しません。
- **自動デプロイ**　GitHub Actions で事前レンダリングを行い、鍵を置かない認証方式（Workload Identity Federation）で Firebase Hosting に公開します。ハッシュで転送対象を絞り、転送漏れや取り違えを防いでいます。
- **集客**　AI エージェントと一緒に 535 ブランドの見込み客リストを作り、メール営業を進めています。

> **ブラウザ検証**　Chromium で WebGL を有効・無効にして確認しました。どちらでも形状と数量の変更が見積依頼の下書きに反映されました。

> **デプロイ実績**　2026 年 12 月 14 日時点で、メインブランチへの push による直近 20 回のうち 19 回が成功。成功ジョブの実行時間の中央値は 93 秒です（待機時間を除く）。

## 越境ECサイトの開発・運用

`Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail`

運営中の多言語ストアで、決済連携、入金照合、AWS へのデプロイを担当しています。購入者が決済画面から戻ると、未払いの注文について決済会社に照会します。確認が取れない場合は、注文番号を引き継いでサポートに問い合わせられます。

**[構成図・決済の調査事例・画面テスト4件](portfolio/commerce/README.ja.md)** · [事例 PDF](portfolio/commerce/ec-case-ja.pdf)

[![決済完了率の推移（28.0% から 43.4%）とテスト用の注文一覧](portfolio/commerce/overview-ja.png)](portfolio/commerce/README.ja.md)

## [Minato](https://github.com/qw1840317740/minato) · 中小企業向け海外営業ワークスペース

`Rust · Axum · SQLite · WebAssembly`

有田焼と八女抹茶を題材に、海外の候補企業の選定、原文確認、英文提案の承認、担当者への引き継ぎまで試せます。Axum サーバーとオフライン版で Rust の業務ロジックを共有しています。未確認の納期を入力した際の承認制御も再現できます。

**[オフラインデモ ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · [ソースコード](https://github.com/qw1840317740/minato) · [営業シート PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [Rust テスト 18 件](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 中小企業向け海外営業ワークスペース](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://github.com/qw1840317740/minato)

## Web サイト・業務システム

_事例は匿名化しています。機能テストはローカルで模擬データと代替サービスを使用し。_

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
