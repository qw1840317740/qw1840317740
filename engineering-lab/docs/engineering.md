# Design Notes & Test Boundaries / 設計判断・测试边界

**English:** [Lab Overview](../README.en.md) · [Profile](../../README.md) &nbsp;|&nbsp; **日本語:** [実験概要](../README.md) · [プロフィール](../../README.ja.md) &nbsp;|&nbsp; **简体中文:** [实验概览](../README.zh.md) · [中文主页](../../README.zh.md)

---

## English · Engineering Notes

I built this standalone suite so reviewers can check payment concurrency, crash recovery, and query indexing behavior without access to private store code or customer records. All fixtures are generated locally.

### Transaction boundary
- [`Race.java`](../src/Race.java) opens 24 connections across two separate JVMs before releasing a shared start barrier. OS scheduling decides the exact arrival order, and an in-memory JVM lock cannot coordinate the second process.
- [`Payment.java`](../src/Payment.java) locks the order row (`FOR UPDATE`) and checks currency and amount. Because distinct orders could contend for a reused receipt reference, [`schema.sql`](../src/schema.sql) places unique constraints on both the receipt key and the order key.
- The crash test halts a worker immediately after inserting the ledger row, before commit. A separate connection checks committed state before and after retry. Provider signature checks, split tenders, refunds, and downstream message consumers are outside this scope.

### Backup and restore timers
[`exercise.py`](../exercise.py) stops writes, records a compressed logical dump and file manifest, shuts down the original MySQL process, initializes a clean data directory, and checks table digests, 24 file hashes, paid-order invariants, and an HTTP order read.

| Timer | Measured | Scope |
| :--- | ---: | :--- |
| Snapshot | `142.0 ms` | Logical dump, compression, file copy, and manifest after initial inventory |
| Import | `1,253.7 ms` | Hash checks, decompression, SQL load, and file copy into clean target |
| First verified read | `2,249.2 ms` | From import start through data checks, Java startup, and validated HTTP response |
| Cold drill | `8,414.0 ms` | Includes fresh MySQL initialization and Java shutdown |

Timers overlap as noted above. The file fixtures are small text files; this does not model cross-region transfer or point-in-time binlog recovery.

### Latency measurement and negative controls
- An early run tested only one order count. [`benchmark.py`](../benchmark.py) compares identical 960-read sequences across `1,000` and `10,000` generated orders, followed by `3,000` paced requests (`80 ms` pause per client, `31.259 s` total).
- In the 50,000-product category test, dropping the `(category, id)` index on the same running JVM checks whether cache warm-up alone explains the change (`70.732 ms` before → `28.875 ms` indexed → `65.236 ms` after removal).
- [`test_audit.py`](../tools/test_audit.py) mutates P95 figures, event counts, restored file counts, and raw sample bytes on temporary copies to verify that [`audit.py`](../tools/audit.py) rejects altered reports.
- Local Lighthouse 12.8.2 (mobile preset) on the static HTML report measured `LCP 0.8 s`, `TBT 30 ms`, and `CLS 0`.
- [GitHub Actions run 49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) repeated the suite on Ubuntu 24.04 with MySQL 8.0.46: catalog P95 measured `28.450 ms` before indexing, `5.044 ms` with the index, and `25.179 ms` after removal, with matching five-table digests after restore.

---

## 日本語 · 設計判断と検証範囲

業務用コードや本番データを開示せずに、決済競合・障害復旧・インデックス設計を第三者が手元で検証できるよう作成した独立実験です。

### トランザクションと排他制御
- プロセス内のロックでは別 JVM からの同時更新を制御できません。[`Race.java`](../src/Race.java) で 2 つの JVM から計 24 接続を同時に開始し、[`Payment.java`](../src/Payment.java) の注文行ロック（`FOR UPDATE`）と [`schema.sql`](../src/schema.sql) の二重一意制約（取引番号・注文番号）で整合性を確認しました。
- 台帳行の挿入直後・コミット前にプロセスを強制停止しても、別接続から見える確定件数は `0 件` のままであり、再試行後に台帳・Outbox とも `1 件` に収束します。

### バックアップ復元と計測範囲
[`exercise.py`](../exercise.py) は書き込み停止後に論理ダンプと 24 ファイルを保存し、元の MySQL 停止後に新規インスタンスへ復元してハッシュ・テーブル集計・HTTP 注文照会を確認します。

| 計測項目（MySQL 8.4.13） | 実測値 | 範囲 |
| :--- | ---: | :--- |
| スナップショット | `142.0 ms` | 論理ダンプ、圧縮、ファイルコピー、マニフェスト作成 |
| インポート | `1,253.7 ms` | ハッシュ照合、展開、SQL 投入、クリーン環境へのファイル配置 |
| 初回正常 HTTP 応答 | `2,249.2 ms` | インポート開始から整合性確認・Java 起動・注文 HTTP 取得まで |
| コールド復旧全体 | `8,414.0 ms` | 新規データ領域の初期化と Java 停止を含む全体時間 |

- 注文 `1,000 件` と `10,000 件` の比較、および `80 ms` 間隔・`3,000 回` の連続照会を [`benchmark.py`](../benchmark.py) に含めています。また、稼働中の同一プロセス上で `(category, id)` インデックスを削除して再計測し、P95 の変化（`70.732 ms → 28.875 ms → 削除後 65.236 ms`）がウォームアップだけではないことを確認しました。
- [`test_audit.py`](../tools/test_audit.py) では一時コピー上で P95・イベント数・復元ファイル数・生サンプルを個別に書き換え、[`audit.py`](../tools/audit.py) が異常として拒否することを確認しています。
- [GitHub Actions #49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620)（Ubuntu 24.04 / MySQL 8.0.46）での再実行では、カタログ P95 が `28.450 ms → 5.044 ms → 25.179 ms` となり、復元後の 5 テーブルのダイジェストはローカル環境と一致しました。

---

## 简体中文 · 设计取舍与测试边界

为了在不公开在营商城代码与业务数据的前提下便于复核并发入账、故障恢复和索引效果，我独立编写了这套本地实验，所有样本均由脚本生成。

### 事务边界与并发控制
- 单进程内存锁无法协调另一个 JVM。[`Race.java`](../src/Race.java) 在两个独立 JVM 中建立 24 个连接并同时放行；[`Payment.java`](../src/Payment.java) 先锁定订单行（`FOR UPDATE`），配合 [`schema.sql`](../src/schema.sql) 中流水号与订单号各自的唯一约束，在同一事务内写入流水、订单状态与待发送事件。
- 崩溃测试在插入流水后、提交事务前直接终止进程，由独立连接确认未产生脏提交，重试后流水与事件各为 `1 条`。签名校验、分笔支付与下游消息投递不在本实验范围内。

### 备份恢复与延迟复测
[`exercise.py`](../exercise.py) 在停写后导出压缩 SQL 与文件清单，关闭原实例并恢复至新初始化的 MySQL 目录，逐项核对 5 张表的数据摘要、24 个文件哈希及 HTTP 订单读取。

| 计时阶段（MySQL 8.4.13） | 实测耗时 | 覆盖范围 |
| :--- | ---: | :--- |
| 快照导出 | `142.0 ms` | 逻辑导出、压缩、文件复制与清单记录 |
| 导入校验 | `1,253.7 ms` | 校验哈希、解压、导入 SQL 并复制文件至空实例 |
| 首次正确读取 | `2,249.2 ms` | 从开始导入起，经数据校验、Java 启动至首次返回正确订单 HTTP 响应 |
| 完整冷恢复 | `8,414.0 ms` | 含新 MySQL 实例初始化与 Java 关闭耗时 |

- [`benchmark.py`](../benchmark.py) 包含 `1,000` 与 `10,000` 订单规模对照及 `3,000` 次带间隔查询，并在同一运行中的 JVM 上删除 `(category, id)` 索引复测（P95：`70.732 ms → 28.875 ms → 删除后 65.236 ms`），排除预热干扰。
- [`test_audit.py`](../tools/test_audit.py) 在临时副本上分别修改分位数、事件条数、文件数量与采样原始字节，确认 [`audit.py`](../tools/audit.py) 能拦截四类错误。
- [GitHub Actions #49436207620](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) 在 Ubuntu 24.04（MySQL 8.0.46）上复跑了全部断言，商品查询 P95 为 `28.450 ms → 5.044 ms → 25.179 ms`，恢复后的 5 表数据摘要与本地一致。
