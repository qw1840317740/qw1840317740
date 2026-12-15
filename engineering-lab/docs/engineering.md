# 設計判断と AI の利用記録 / Engineering notes

[日本語](../README.md) · [中文](../README.zh.md) · [English](../README.en.md)

## AI に任せた作業と、結果の確かめ方

依頼の目的は、業務用コードを開示せずに、決済の競合や復旧への対応を第三者が検証できるようにすることでした。AI エージェントがこの独立実験の実装、テストの実行、レポート作成を担当しました。レビューの際は次の 3 点をコードと実測値から確認できます。

1. プロセス内だけの排他では別 JVM を制御できません。[注文行のロック](../src/Payment.java) と [一意制約](../src/schema.sql) を組み合わせ、別接続で確定済みの件数を確認します。
2. 最初の測定では注文データ量の比較が不足していました。[測定手順](../benchmark.py) に 1,000 件と 10,000 件の比較、間隔を空けた 3,000 回の照会を追加しました。各規模には別途 7 件の決済用データがあります。
3. 正常なレポートだけでは検証スクリプト自体を評価できません。[異常系テスト](../tools/test_audit.py) は一時コピーで P95、イベント数、復元ファイル数、サンプル本体を個別に変更し、想定した理由で拒否されることを確認します。

## AI 辅助开发记录

目标是让第三方在没有内部代码和账号的情况下复跑关键故障。AI 代理编写了这套独立实现、执行实验并生成报告。并发用两个独立进程复现，结果由新连接读取。初测只有一种订单数据规模，随后补上两种规模对照和带间隔的连续查询。校验器另有四个故意改错的样本。这里没有独立人工评审记录，也没有人工开发用时对照，无法据此估计 AI 节省的工时。

## Review guide

An AI coding agent implemented the standalone model, executed the drills and prepared the report. The request was to make engineering decisions reviewable without disclosing production code. No claim about authoring speed or independent human review follows from these checks.

### Transaction boundary

- [Race.java](../src/Race.java) opens both sets of connections before releasing a shared start barrier. Scheduling remains up to the OS. A JVM-local lock would leave the other worker uncoordinated.
- [Payment.java](../src/Payment.java) locks the order and checks amount and currency. One receipt can fund one order. A second receipt on a paid order needs review. Distinct orders can contend for a receipt, so the ledger has a unique receipt key as well as a unique order key.
- The crash hook halts a process immediately after the insert. A separate client verifies committed state before and after retry. Normal replays cover a repeated success. External provider retries, signature validation, split tenders, refunds and outbox consumers require separate tests. A single outbox row cannot prove a single delivery.

### Recovery boundary

[The restore drill](../exercise.py) pauses writes before the logical dump and file copy. The original process stops before the new data directory is initialized. Integrity checks include the compressed dump, file inventory, table counts, ordered data dump digest, paid-state relationships and an HTTP order lookup.

| Timer | Measured | Scope |
| --- | ---: | --- |
| Snapshot | 142.0 ms | Dump, compression, file copy and manifest after initial inventory |
| Import | 1,253.7 ms | Check hashes, decompress, load SQL and copy files to the clean target |
| First correct read | 2,249.2 ms | Same start as import, through data checks, Java startup and a validated HTTP response |
| Cold drill | 8,414.0 ms | Includes instance initialization and Java shutdown, excludes final MySQL shutdown |

These timers overlap. The file fixtures are small text labels. This does not measure point-in-time recovery, concurrent file changes, cross-region transfer or a production recovery objective.

### Performance boundary

The pilot only measured one order dataset size. The published run compares the same 960 lookups against 1,000 and 10,000 generated order rows, plus seven payment fixtures in each case. The final stage pauses 80 ms per client before each of 3,000 requests and lasted 31.259 s. It is a short paced check. Query warm-up and OS scheduling affect the results.

The category test uses the same request IDs in each arm and validates the ordered result. P95 is observation 380 of 400 sorted durations. A repeated baseline helps examine warm-up effects. The experiment does not isolate index maintenance cost or all cache effects. MySQL may also cover this query using a secondary category key with the implicit InnoDB primary key. The experiment compares against having no category key.

[The audit](../tools/audit.py) checks the root Python runner files and src/ against a digest, hashes the samples, recomputes percentiles and checks recorded outcomes. A matching digest checks consistency only. Rerun the experiment to test the behavior independently. Set LAB_JDBC to a pre-downloaded Connector/J file for offline use, or MYSQL_HOME_LAB to the MySQL installation prefix for a nonstandard installation with binaries on PATH.

### Report UI only

On this static report, local Lighthouse 12.8.2 with the mobile preset measured LCP 0.8 s, total blocking time 30 ms and CLS 0. This is one local page load. The commerce site was never contacted. [The optional UI check](../tools/ui_check.py) exercises all three controls and the plan disclosure at 375 and 1,100 px with Python Playwright and Chromium.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tools/ui_check.py
```

Use CHROMIUM to select an existing executable. The UI check refreshes the local preview screenshot.

### Reproduction on a second host

[GitHub Actions run 49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) repeated the assertions on Ubuntu 24.04 with MySQL 8.0.46. Catalog P95 was 28.450 ms before indexing, 5.044 ms with the index and 25.179 ms after removal. The five-table digest matched the local MySQL 8.4.13 run. Compare phases within each host. The hardware, scheduling and MySQL versions differ.
