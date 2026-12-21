![ISLANDO · Full-stack web and product development](portfolio/hero-en.png)

**English** · [日本語](README.ja.md) · [简体中文](README.zh.md)　|　**[One-page portfolio PDF](portfolio/ISLANDO-en.pdf)** · **[Commerce case study PDF](portfolio/commerce/ec-case-en.pdf)** · **[Minato live demo](https://minato-porcelain.grittyhero4096.chatgpt.site)**

I take online stores, 3D configurators, and B2B sales tools from requirements through frontend and backend implementation to production and maintenance. On AWS and Google Cloud, I handle server provisioning, Docker deployments, DNS/HTTPS/CDN configuration, and day-to-day operations. Working languages: English, Japanese, and Chinese (`UTC+9`).

## Cross-border commerce · Three-language store to fulfillment

`Vue 3 · Java 17 · MySQL · Redis · Docker · Caddy · AWS Lightsail`

I built and run this live cross-border store on my own, covering the storefront, Java backend extensions on Yudao, and AWS operations. Shoppers browse and pay in Simplified Chinese, Traditional Chinese, or English, check international shipping by weight, track parcels, and submit item-level support requests. On the operations side, staff consolidate purchasing quantities across open orders by product and switch back to per-order line items when packing boxes.

**[Storefront, purchasing console & architecture](portfolio/commerce/README.en.md)** · **[Case study PDF (EN, 3 pp.)](portfolio/commerce/ec-case-en.pdf)** · [日本語 PDF](portfolio/commerce/ec-case-ja.pdf) · [中文 PDF](portfolio/commerce/ec-case-zh.pdf)

[![Storefront, purchasing console, checkout validation, and support screens using fictional products and test orders](portfolio/commerce/overview-en.png)](portfolio/commerce/README.en.md)

Comparing two consecutive 14-day production cohorts (Nov 16–29 vs. Nov 30–Dec 13, 2026; weekly rollups as of Dec 14 noon JST), order volume grew **112%**, new registrations rose **65.5%**, and the share of paid orders moved from **28.0% to 43.4%** (includes refunded orders and unattempted checkouts; reported as cohort movement rather than attributed to a single release).

### [Engineering Lab · What happens when 24 workers confirm one payment?](engineering-lab/README.en.md)

`Java 21 · MySQL 8 · JDBC · Python · GitHub Actions`

Because the live store's payment code and records are private, I wrote a standalone Java and MySQL test suite using synthetic fixtures so anyone can reproduce the concurrency and recovery checks locally or in CI.

[![Two JVMs confirming one receipt across 24 connections, paired with a 50,000-row MySQL index comparison](engineering-lab/reports/preview.png)](engineering-lab/README.en.md)

| Question | What the suite verifies |
| :--- | :--- |
| Why not lock inside the JVM? | Webhooks and client status checks can land on separate processes. [`Payment.java`](engineering-lab/src/Payment.java) locks the order row (`FOR UPDATE`) and writes the ledger entry, order state, and outbox row in one transaction under unique receipt and order keys ([`schema.sql`](engineering-lab/src/schema.sql)). Across 24 concurrent connections from two JVMs, MySQL commits **1 ledger row and 1 outbox event**, returning 23 replays. |
| What if a worker crashes mid-commit? | Killing the JVM right after the ledger insert leaves **0 committed rows** when checked from another connection, and retrying posts cleanly once. Mismatched amounts, wrong currencies, or payments after cancellation keep the order state intact and record a row for review. |
| Was the `-59.2%` P95 drop just warm-up? | Querying the latest 20 items in a category across 50,000 products dropped from **70.732 ms to 28.875 ms P95** with a `(category, id)` covering index. Dropping the index on the same warmed JVM and MySQL instance brought P95 back to **65.236 ms** across 7,720 checked HTTP reads. |

[Source & reproduction guide](engineering-lab/README.en.md) · [Design notes](engineering-lab/docs/engineering.md) · [GitHub Actions run](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [Auditor negative tests](engineering-lab/tools/test_audit.py)

## [Minato](https://github.com/qw1840317740/minato) · Overseas sales workspace for Japanese SMEs

`Rust · Axum · SQLite · WebAssembly · Canvas`

Built around Arita porcelain and Yame matcha export scenarios, Minato lets small teams rank prospective overseas buyers, read the matched source sentences, approve an English outreach draft, and export a handoff PDF or CSV. The Axum + SQLite server and the zero-install offline browser build share the same Rust core crate.

**[Live demo (no sign-in)](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [Offline demo ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [Source](https://github.com/qw1840317740/minato) · [Sales handoff PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 Rust tests](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · Overseas sales workspace for Japanese SMEs](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

Try adding `We ship within three days.` to a proposal draft: the approval check catches the unverified delivery promise and blocks sign-off. Companies whose websites explicitly decline cold outreach (such as *Halcyon Goods*, despite an 82/100 fit score) have drafting disabled automatically. Revision numbers in SQLite (`HTTP 409`) and `Web Locks API` in the browser prevent printing stale handoff sheets when another tab puts an account on hold.

## Websites and business applications

_Client projects below are anonymized. Functional checks ran locally against mock services, and deployment timings come from GitHub Actions logs._

### 3D product configurator and quote pipeline

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

![3D viewport decoupled from selection state and automated hash-diff release pipeline](portfolio/systems-en.png)

Customers switch materials and drag an uploaded logo on the model while quote drafts read from a separate selection store rather than the 3D scene. In Chromium tests with WebGL both enabled and disabled, changing designs and quantities updated the quote draft identically. GitHub Actions prerenders pages and uploads only changed file hashes to Firebase Hosting: as of Dec 14, 2026, **19 of the last 20** main-branch pushes succeeded with a **93-second** median runtime (excluding queue wait).

### Transactional web & internal tools

| Project | Stack | Implementation & local verification |
| :--- | :--- | :--- |
| **Online store & order admin** | `Next.js · TypeScript · React` | Search, wishlists, checkout, and order management. To prevent stale cart totals, the order endpoint reloads catalog prices on submit (a cart price of `900` against a current price of `1,200` × 2 billed `2,400`; empty carts, missing items, or unverified accounts wrote no orders across **6 API checks**). |
| **B2B wholesale catalog** | `Node.js · JavaScript · PostgreSQL` | Brand catalog, saved product lists, and bulk quote requests sharing one reference ID across the receipt screen and staff email. Across **3 API checks**, rejected mail delivery triggered a database rollback and invalid emails skipped both DB and mail calls. |
| **Multilingual automotive site** | `Next.js · next-intl · Prisma · Zod` | Localized pages with `next-intl`, validated buyer requirements with `Zod`, and stored inquiries via `Prisma` with email notifications and quote-status tracking for staff. |
| **Sales research & drafting desk** | `Next.js · TypeScript · PostgreSQL · LLM API` | Combined prospect search, website summaries, fit scoring, and revision prompts in one workspace, keeping review and sending under staff control. |

## Open-source developer tools

| [Branch Map](https://github.com/qw1840317740/branch-map) · Live preview | [Whiplash](https://github.com/qw1840317740/whiplash) · Local test report |
| :--- | :--- |
| ![Quote planning with sample data](portfolio/branch-map.png) | ![43 tests passed, plus a simulated Stop hook walkthrough](portfolio/whiplash.png) |
| Sample quote-planning walkthrough · [Reproduction steps](verification/README.md) | 43 unit & regression tests · [Run the suite](verification/whiplash.md) |

* **[Branch Map](https://github.com/qw1840317740/branch-map)** (`Python · JavaScript · Graphviz`): Renders a live discussion graph while comparing options in Codex. Unchanged polls return `HTTP 304`, edits produce fresh snapshots, and invalid edges reject without overwriting the last good PNG. [Reproduce 3 checks](verification/README.md) · [Browser client](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [Renderer & HTTP server](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138)
* **[Whiplash](https://github.com/qw1840317740/whiplash)** (`Python · Zero dependencies · GitHub Actions`): A Stop-hook completion checker for Claude Code and Codex that keeps long tasks running until `.whiplash/PLAN.md` and your verification command pass. Regression tests distinguish passive tool listings from real invocations so unrelated sessions are left alone. [Session check](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [Regression test](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI workflow](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
