# Engineering Lab · Two workers, one receipt

**English** · [日本語](README.md) · [简体中文](README.zh.md)　/　[Back to Profile](../README.md)

A webhook and a reconciliation job both confirm the same payment. Which worker posts it? What if that process dies between writing the ledger and updating the order?

This independent Java and MySQL experiment uses synthetic orders, products and files. All measurements come from a local run.

[Transaction](src/Payment.java) · [Schema](src/schema.sql) · [Race](src/Race.java) · [Assertions](exercise.py) · [Run data](reports/run.json) · [AI use and trade-offs](docs/engineering.md)

![Report showing one ledger entry after 24 attempts and three catalog latency measurements](reports/preview.png)

## Check committed state from a separate connection

| Exercise | Observed outcome |
| --- | --- |
| Two JVMs, 12 connections each, one receipt | One posting, 23 replays, one outbox row |
| 100 sequential deliveries | Only the first posted |
| Kill the worker after ledger insert, before commit | Order remained open, no ledger or outbox rows. Retry produced one of each |
| Wrong amount or currency, late payment, second capture, receipt reused across orders | Preserved order state and flagged each case for review |
| Restore to a new instance after shutting down the original | Data digest across five tables and all 24 file hashes matched. A damaged copy failed verification |

A row lock serializes updates to the order. Unique constraints protect receipts and orders. Ledger, state and outbox changes commit together. Inputs represent authenticated full payments from one provider. Signing, external charges and message delivery are outside the test.

## Repeat the baseline after removing the index

Each catalog request returns the latest 20 IDs for one category among 50,000 products. MySQL switched from filtering a reverse primary-key scan to a covering lookup on `(category, id)`. The JVM stayed up while the index was added and removed.

| 400 reads per phase | P50 | P95 | P99 |
| --- | ---: | ---: | ---: |
| Before | 25.276 ms | 70.732 ms | 80.588 ms |
| With index | 3.607 ms | 28.875 ms | 33.885 ms |
| Removed | 23.518 ms | 65.236 ms | 84.304 ms |

Eight clients excluded ten warm-ups each per phase. Across seven stages including order reads and prefix searches, all 7,720 measured responses matched the expected status and content. This short loopback run cannot establish production capacity.

## Reproduce

From this directory, use Python 3.10+ to recompute 21 percentiles from the [raw samples](reports/requests.csv.gz) and exercise four negative controls. Both commands use only the standard library.

```sh
python3 tools/audit.py
python3 tools/test_audit.py -v
```

For a full run use a non-root Linux user, JDK 21, curl and MySQL 8.4 binaries (`mysqld`, `mysql`, `mysqldump`) on PATH. The runner downloads and verifies Connector/J 8.4.0 and starts disposable loopback instances.

```sh
python3 verify.py
python3 tools/audit.py latest
python3 tools/render.py latest
```

Download and open the [published report](reports/index.html) locally to switch percentiles and inspect query plans. Reruns write a separate `latest/index.html`.
