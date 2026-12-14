# 職務経歴書

**樊 仕駿（ハン シシュン / FAN SHIJUN）**　埼玉県在住 · GitHub [qw1840317740](https://github.com/qw1840317740)

[简体中文](RESUME.zh.md) · **日本語** · [English](RESUME.en.md) · [Word 版](RESUME.ja.docx) · [GitHub プロフィール](../README.ja.md)

## 職務要約

AI コーディングエージェント（Codex、Claude Code）を使い、業務の課題を動くシステムにする開発者です。要件と完了条件を決め、実装をエージェントに任せ、テストと実データで確認してから運用に乗せます。現在は埼玉の企業で AI 活用、Web 開発、ERP、業務自動化を担当しています。個人では、オンチェーン市場データの意思決定支援システム MemeScope を設計・運用し、湾岸諸国向けの香水パッケージ事業 Qarura を立ち上げました。

## 職務経歴

**埼玉県の企業（社名非公開）**　在職中

- AI 活用、Web 開発、ERP、業務自動化を担当。中古車・B2B 事業に関わる業務を支えています。
- Google Cloud と AWS で、AI を活用してサーバー設定、デプロイ、障害調査を行い、DNS・HTTPS・CDN を管理しています。

## 主なプロジェクト

**MemeScope**　オンチェーン市場データの意思決定支援システム（個人開発）

- Solana 上のウォレットの売買を追跡し、追随戦略を模擬口座で検証するシステム。実際の取引への署名や送信は行いません。
- 設計と方針決定を担当し、実装の大部分は AI コーディングエージェントが担当。決定記録と引き継ぎ文書で、別のエージェントや PC から作業を再開できるようにしました。
- Python 3.12 のサーバーと Node.js の取引解析サービスを VPS 上で systemd と nginx により運用。売却見積の API 呼び出しを一つのキューにまとめ、提供元の上限の 80% に抑えました。
- 解析できない取引は価格を推測せず未解析として記録。戦略の変更は期間外データでの検証、既存方式との比較、人の承認を経て切り替えます。2026 年 11 月 5 日時点で VPS 上の全テスト 944 件が合格。

**Qarura**　GCC 向け香水パッケージ事業（個人事業、[qarurapack.com](https://qarurapack.com/)）

- 小規模な香水ブランド向けに、ボトルと化粧箱のオリジナルセットを 100 セットから提供。英語とアラビア語のサイトを構築しました。
- Three.js の 3D スタジオで、ロゴをボトルと箱に配置してプレビューし、そのまま見積依頼に進めます。
- GitHub Actions から鍵を置かない認証方式で Firebase Hosting に自動デプロイ。2026 年 12 月 14 日時点で直近 20 回中 19 回成功、実行時間の中央値 93 秒。
- AI エージェントと 535 ブランドの見込み客リストを作成し、メール営業を進めています。

**越境 EC サイト**（運営中）　Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail

- 多言語ストアの決済連携、入金照合、AWS へのデプロイを担当。決済画面から戻った未払い注文を決済会社に照会し、確認できない場合は注文番号付きでサポートに問い合わせられるようにしました。
- 注文に占める支払完了の割合が 28.0% から 43.4% に上がりました。[事例](../portfolio/commerce/README.ja.md)

**Minato**　中小企業向け海外営業ワークスペース（公開、Rust · Axum · SQLite · WebAssembly）

- 候補企業の選定から英文提案の承認、担当者への引き継ぎまでを再現。サーバー版とオフライン版で Rust の業務ロジックを共有し、テスト 18 件。[ソース](https://github.com/qw1840317740/minato)

**その他の開発**

- EC サイト・受注管理（Next.js · TypeScript）、法人向け卸売サイト（Node.js · PostgreSQL）、多言語の自動車購入支援サイト（Next.js · next-intl · Prisma）、AI 営業支援ツール（Next.js · LLM API）。
- 公開ツール：[Whiplash](https://github.com/qw1840317740/whiplash)（Claude Code と Codex 向けの完了確認ツール、テスト 43 件、CI）、[Branch Map](https://github.com/qw1840317740/branch-map)（議論の分岐図のライブプレビュー）。

## スキル

- **AI 開発**　Codex、Claude Code、エージェント用スキル・フックの開発、LLM API の業務組み込み
- **言語**　TypeScript、JavaScript、Python、Java、Rust
- **フレームワーク**　Vue 3、React、Next.js、Node.js、Axum、Three.js
- **データ**　MySQL、PostgreSQL、SQLite、Redis、Prisma
- **インフラ**　AWS（Lightsail）、Google Cloud、Firebase Hosting、Docker、GitHub Actions、systemd、nginx

## 学歴

専門学校 国際情報学科 卒業（専門士）

## 語学

中国語、日本語、英語
