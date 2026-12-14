# ISLANDO · Web 開発と AI コーディング支援ツール

[简体中文](README.md) · **日本語** · [English](README.en.md)

勤務先では、現在稼働中の複数の Web プロジェクトに携わっています。ここでは、AI を使った開発で感じた二つの課題と、それぞれに取り組んだ公開プロジェクトを紹介します。

| プロジェクト | 開発のきっかけ | 主な技術 |
| --- | --- | --- |
| [Whiplash](https://github.com/qw1840317740/whiplash) | AI が完了を報告したとき、実際に要件を満たしているか確認したい | Python、Claude Code、Codex、GitHub Actions |
| [Branch Map](https://github.com/qw1840317740/branch-map) | 複数の案を検討した後で、判断の根拠をたどりたい | Python、Graphviz、JavaScript、Markdown |

## Whiplash · 終了時にコマンドで完了条件を検証する

たとえば不具合の修正なら、事前に回帰テストの実行コマンドを指定します。エージェントが作業を終えようとすると、Stop フックがチェックリストを確認し、指定したコマンドを実行します。全項目にチェックが入っていても、テストが失敗すれば修正を続けるよう促します。

**どのセッションに作業の継続を促すべきか。** 同じディレクトリで、一方のセッションがテストを修正し、もう一方が CSS を編集しているとします。Codex はインストール済みのツールを各セッションに表示するため、履歴に `whiplash` という名前があるだけで判定すると、CSS の編集まで止めてしまいます。

そこで、まだセッションに紐づいていないタスクについて、三つの履歴を使って挙動を確認します。

| セッションの履歴 | 期待する動作 |
| --- | --- |
| CSS の相談のみ | 終了を許可し、タスクは未割り当てのままにする |
| Whiplash の説明が自動表示されたのみ | 終了を許可し、タスクは未割り当てのままにする |
| `whiplash.py status` を実行し、未完了の項目がある | セッションを紐づけ、作業の継続を促す |

[判定ロジック](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回帰テスト](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI の実行履歴](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)

## Branch Map · 前回の判断を踏まえて議論を再開する

見積管理ツールの需要を 4 週間で確かめるなら、Web での取り込み、手作業での整理、顧客に記入してもらう表のどれから試すべきでしょうか。

[サンプルケース](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-map.md)では、顧客は過去の見積書を送ることには前向きでも、長い入力フォームには抵抗があります。そこで表は社内で項目を照合するために使い、5 件のうち 4 件以上で項目を共通化できたら Web での取り込みに進むことにしました。

各案に固定の ID を付け、判断の根拠と次に検証する条件を Markdown に保存します。次のセッションでは「手作業での整理」に戻り、項目の照合から再開できます。

**プレビューを更新しても、過去の会話に貼った図はそのまま残す。** 同じデータから PNG と SVG を生成し、内容のハッシュを版の識別に使っています。会話には版ごとの画像を貼り、プレビューは固定のファイル名を参照します。書き込みを終えてからファイルを置き換えることで、ブラウザが生成途中の画像を読み込むのを防ぎます。

[描画とスナップショットの実装](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L62-L98) · [検討開始から再開までの流れ](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)
