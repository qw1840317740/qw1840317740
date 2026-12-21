# Architectural Decisions & AI Audit Notes / 設計判断・架构取舍

**English:** [Lab Overview](../README.en.md) · [Profile](../../README.md) &nbsp;|&nbsp; **日本語:** [実験概要](../README.md) · [プロフィール](../../README.ja.md) &nbsp;|&nbsp; **简体中文:** [实验概览](../README.zh.md) · [中文主页](../../README.zh.md)

---

## English · Architectural Boundaries & Review Guide

The goal of this standalone suite is to make production concurrency, crash-recovery, and indexing trade-offs verifiable by third parties without exposing proprietary commerce source code or customer records. An AI coding agent assisted with scaffolding the standalone runner and report templates under explicit architectural constraints; every guarantee below is enforced by deterministic database invariants and audited against raw telemetry.

### 1. Why key engineering iterations overturned naive defaults
1. **Cross-JVM coordination over in-process locks**: [`Race.java`](../src/Race.java) opens 24 independent MySQL connections across **two separate JVMs** behind a shared start barrier. Because in-memory `synchronized` locks cannot coordinate separate OS processes, [`Payment.java`](../src/Payment.java) serializes mutations with `SELECT ... FOR UPDATE` on the order row plus dual `UNIQUE` keys on both receipt ID and order ID ([`schema.sql`](../src/schema.sql)).
2. **Dataset scaling & baseline reversal**: An initial pilot measured only one order table size and a two-step index check. [`benchmark.py`](../benchmark.py) was expanded to compare `1,000` vs. `10,000` order cohorts, run `3,000` paced reads (`80 ms` pause per client), and **drop the `(category, id)` index on the same live JVM** to rule out buffer-pool warm-up as the cause of the `-59.2%` P95 drop.
3. **Negative controls for the auditor itself**: Passing on clean data does not prove a verifier catches tampering. [`test_audit.py`](../tools/test_audit.py) mutates P95 figures, outbox counts, restored file counts, and raw sample bytes on temporary copies to verify that [`audit.py`](../tools/audit.py) rejects every corruption path.

### 2. Transaction & crash boundaries
- One receipt can fund at most one order; a second receipt arriving on an already paid order, a late capture after cancellation, or a currency/amount mismatch leaves the order state untouched and records an exception row in `review`.
- A crash hook halts the worker immediately after inserting the ledger row (before `COMMIT`). An external connection confirms `0` committed ledger or outbox rows; retrying converges cleanly to `1` ledger entry and `1` outbox event. Signature verification, split tenders, and downstream outbox consumers are outside this harness.

### 3. Backup & cold-restore timers
[`exercise.py`](../exercise.py) pauses writes, takes a compressed logical dump plus file inventory, stops the source MySQL process, initializes a clean instance, and verifies table digests, 24 file SHA-256 hashes, relational invariants, and a live HTTP order lookup.

| Timer | Measured | Scope |
| :--- | ---: | :--- |
| **Snapshot** | `142.0 ms` | Logical dump, compression, file copy, and manifest after initial inventory |
| **Import** | `1,253.7 ms` | Hash verification, decompression, SQL load, and file restore into clean target |
| **First verified HTTP read** | `2,249.2 ms` | From import start through invariant checks, Java service boot, and validated HTTP read |
| **Full cold drill** | `8,414.0 ms` | Includes fresh MySQL instance initialization and Java shutdown |

*Note: Timers overlap as described; fixtures are synthetic text files and do not model cross-region transfer or PITR binlog replay.*

### 4. Cross-host reproduction (Local MySQL 8.4 vs. GitHub Actions MySQL 8.0)
- **Local run (`MySQL 8.4.13`)**: Catalog P95 moved from **`70.732 ms`** (unindexed) → **`28.875 ms`** (indexed, `-59.2%`) → **`65.236 ms`** (index dropped). Static report UI checked at `375 px` and `1,100 px` via [`ui_check.py`](../tools/ui_check.py) (Lighthouse 12.8.2 mobile preset: `LCP 0.8 s`, `TBT 30 ms`, `CLS 0`).
- **Hosted CI run ([GitHub Actions #49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620), Ubuntu 24.04, `MySQL 8.0.46`)**: Catalog P95 moved from **`28.450 ms`** → **`5.044 ms`** → **`25.179 ms`**, and the five-table post-recovery data digest matched the local MySQL 8.4.13 run byte-for-byte.

---

## 日本語 · 設計境界とレビューガイド

業務用コードや本番データを開示せずに、決済競合・障害復旧・インデックス設計の妥当性を第三者が検証できるよう構築した独立実験です。AI コーディング支援を用いて実験ランナーとレポートを実装し、以下のアーキテクチャ制約と異常系テストによって品質を担保しています。

1. **JVM 内ロックではなく DB 行ロック＋二重一意制約を採用**：複数プロセス間の競合（Webhook と照会ジョブの同時到達）は JVM メモリ上の排他制御では防げません。[`Payment.java`](../src/Payment.java) の `FOR UPDATE` 行ロックと [`schema.sql`](../src/schema.sql) の取引番号・注文番号それぞれの `UNIQUE` 制約により、2 JVM・24 接続の同時確定でも**入金 1 件・Outbox 1 件**に収束させ、コミット前強制終了時の完全ロールバックも別接続から検証しました。
2. **ウォームアップ仮説を排除する「インデックス削除後の再計測」**：初回の単一規模計測を見直し、[`benchmark.py`](../benchmark.py) に注文 `1,000 件` と `10,000 件` の比較および `80 ms` 間隔・`3,000 回` の連続照会を追加。さらに稼働中の同一 JVM・MySQL 上で `(category, id)` インデックスを削除して再計測することで、P95 短縮（`70.732 ms → 28.875 ms → 削除後 65.236 ms`）がキャッシュ効果ではないことを実証しました。
3. **監査スクリプト自体の異常系テスト**：[`test_audit.py`](../tools/test_audit.py) で P95 値・イベント数・復元ファイル数・生サンプルを一時コピー上で意図的に改ざんし、[`audit.py`](../tools/audit.py) が確実に拒否することを検証しています。

| 復旧フェーズ計測（ローカル MySQL 8.4.13） | 実測値 | 計測範囲 |
| :--- | ---: | :--- |
| **スナップショット取得** | `142.0 ms` | 論理ダンプ、圧縮、ファイルコピー、マニフェスト出力 |
| **クリーン環境へのインポート** | `1,253.7 ms` | ハッシュ照合、展開、SQL 投入、24 ファイル復元 |
| **初回正常 HTTP 応答まで** | `2,249.2 ms` | インポート開始から整合性検査・Java 起動・HTTP 注文照会成功まで |
| **コールド復旧ドリル全体** | `8,414.0 ms` | 新規 MySQL データ領域の初期化と Java 停止を含む全体時間 |

* **別ホストでの再現（[GitHub Actions #49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) / Ubuntu 24.04・MySQL 8.0.46）**：商品カタログ P95 は追加前 `28.450 ms` → 追加後 `5.044 ms` → 削除後 `25.179 ms` と同じ傾向を示し、復元後の 5 テーブルのデータダイジェストはローカルの MySQL 8.4.13 と完全に一致しました。

---

## 简体中文 · 架构取舍与审计指南

本实验旨在不暴露在营商城私有源码与生产数据的前提下，让技术评审官能够独立复跑并核验高并发入账、崩溃恢复与索引优化边界。实验脚手架与报告生成使用了 AI 编码辅助，但所有核心架构约束与反向防篡改校验均由确定性规则锁定：

1. **跨进程并发下摒弃 JVM 锁，采用数据库行锁与双唯一键**：[`Race.java`](../src/Race.java) 在两个独立 JVM 中预先建立 24 条连接并同时释放起跑屏障；[`Payment.java`](../src/Payment.java) 通过订单行 `FOR UPDATE` 排他锁与流水号、订单号双重唯一约束（[`schema.sql`](../src/schema.sql)），确保账本流水、订单状态与 Outbox 事件同事务提交，并在进程中途强杀后干净回滚。
2. **补齐数据规模对照与“删索引复测”控制组**：针对初版仅测单一订单规模的不足，在 [`benchmark.py`](../benchmark.py) 中补齐 `1,000` 与 `10,000` 订单规模对照及 `3,000` 次带间隔持续查询，并在同一预热完成的 JVM 实例上删除 `(category, id)` 覆盖索引复测（P95：`70.732 ms → 28.875 ms → 删除后 65.236 ms`），严谨排除缓存预热假象。
3. **针对审计器本身的反向篡改单测**：[`test_audit.py`](../tools/test_audit.py) 在临时副本上分别篡改 P95 数值、事件条数、恢复文件数与原始采样字节，验证 [`audit.py`](../tools/audit.py) 对四类伪造均能精准拦截。

| 备份与冷恢复阶段计时（本地 MySQL 8.4.13） | 实测耗时 | 计时覆盖范围 |
| :--- | ---: | :--- |
| **生成一致性快照** | `142.0 ms` | 逻辑导出、压缩、文件拷贝与清单摘要生成 |
| **新实例导入校验** | `1,253.7 ms` | 校验哈希、解压、导入 SQL 并恢复 24 个文件至干净实例 |
| **首次正确 HTTP 读单** | `2,249.2 ms` | 从开始导入起，经不变量核对、Java 服务启动至首次返回正确订单响应 |
| **完整冷恢复演练** | `8,414.0 ms` | 含新 MySQL 实例初始化与 Java 服务关闭全过程 |

* **异机 CI 复跑对照（[GitHub Actions #49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) / Ubuntu 24.04 · MySQL 8.0.46）**：商品分类查询 P95 为添加前 `28.450 ms` → 添加后 `5.044 ms` → 删除后 `25.179 ms`，且恢复后 5 张表的数据摘要与本地 MySQL 8.4.13 运行结果逐字节一致。
