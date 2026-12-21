![ISLANDO · Full-Stack & AI Product Engineering](portfolio/hero-en.png)

<p align="center">
  <strong>English</strong> · <a href="README.ja.md">日本語</a> · <a href="README.zh.md">简体中文</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="portfolio/ISLANDO-en.pdf"><strong>One-Page Portfolio PDF</strong></a> ·
  <a href="portfolio/commerce/ec-case-en.pdf"><strong>Commerce Case Study PDF (3 pp.)</strong></a> ·
  <a href="https://minato-porcelain.grittyhero4096.chatgpt.site"><strong>Live Rust + WASM Demo</strong></a>
</p>

<!-- Contact Bar: Run `PORTFOLIO_EMAIL=you@domain.com PORTFOLIO_LINKEDIN=https://linkedin.com/in/... python3 tools/build_all.py` or edit below to publish direct contact links. -->
> **Collaboration & Availability** — Full-stack & AI product engineer operating across **English, Japanese, and Chinese** (`UTC+9`, async-first overlap with US West, Europe, and APAC). Open to remote engineering roles and technical product engagements via [GitHub (@qw1840317740)](https://github.com/qw1840317740).

---

## 01 · Production Commerce & Concurrency Verification

### Live Cross-Border Storefront & Fulfillment System
`Vue 3 · Java 17 (Yudao / Spring) · MySQL · Redis · Docker · Caddy · AWS Lightsail`

I architected, extended, and operate a live trilingual cross-border store end-to-end as the sole engineer. Customers browse and check out in **Simplified Chinese, Traditional Chinese, or English**, calculate weight-tiered international shipping, track parcels, and file item-level after-sales claims. On the operator side, a dual-projection purchasing console **aggregates demand across open orders by SKU** while preserving **per-order item breakdowns** for packing, reconciliation, and exception handling.

**[Read the Full System Case Study](portfolio/commerce/README.en.md)** · **[3-Page Case Study PDF (EN)](portfolio/commerce/ec-case-en.pdf)** · [日本語 PDF](portfolio/commerce/ec-case-ja.pdf) · [中文 PDF](portfolio/commerce/ec-case-zh.pdf)

[![Live storefront, SKU-consolidated purchasing console, checkout validation, and support handoff using anonymized catalog data](portfolio/commerce/overview-en.png)](portfolio/commerce/README.en.md)

* **Production cohort trajectory** *(weekly rollups as of Dec 14, 2026 JST)*: Comparing Nov 16–29 vs. Nov 30–Dec 13, order volume grew **+112%**, new registrations rose **+65.5%**, and the paid-order share moved from **28.0% to 43.4%** (+15.4 pp; includes post-payment refunds and unattempted checkouts, reported strictly as cohort movement rather than single-change causal attribution).
* **Frontend & state resilience**: Monotonic request sequence IDs prevent out-of-order shipping/coupon repricing responses from overwriting newer totals; optimistic purchasing toggles roll back cleanly to server truth on write failure.

### [Engineering Lab · What happens when 24 workers confirm one payment across 2 JVMs?](engineering-lab/README.en.md)
`Java 21 · MySQL 8 · JDBC Transactions · Python Audit Harness · GitHub Actions CI`

Because production payment code and customer ledgers are private, I built a standalone, zero-dependency Java + MySQL fault-injection suite using synthetic fixtures so any reviewer can verify the concurrency and recovery guarantees independently.

[![Engineering Lab report: 2-JVM 24-connection payment race and 50,000-row MySQL index benchmark](engineering-lab/reports/preview.png)](engineering-lab/README.en.md)

| Engineering Question | Architectural Decision & Verification Result |
| :--- | :--- |
| **Why not synchronize inside the JVM?** | Payment webhooks and active client polling can hit separate processes simultaneously. [`Payment.java`](engineering-lab/src/Payment.java) locks the order row (`FOR UPDATE`) and commits the ledger entry, order transition, and transactional outbox event atomically under dual `UNIQUE` constraints ([`schema.sql`](engineering-lab/src/schema.sql))—yielding **1 ledger row, 1 outbox event, and 23 clean replays** across 24 concurrent connections from 2 JVMs. |
| **What if the JVM dies mid-transaction?** | A crash hook halts the worker immediately after inserting the ledger row. An external connection confirms **0 committed ledger/outbox rows**; retrying converges cleanly to **1 posted payment**. Currency/amount mismatches and post-cancellation captures route to a `review` table without mutating order state. |
| **Was the `-59.2%` P95 drop just cache warm-up?** | Fetching the latest 20 items by category across 50,000 products dropped from **70.732 ms → 28.875 ms P95** after adding a `(category, id)` covering index. Dropping the index on the *same* warmed Java + MySQL process returned P95 to **65.236 ms**, ruling out warm-up artifacts across **7,720 validated HTTP reads**. |

**[Inspect Source & Re-run Guide](engineering-lab/README.en.md)** · **[Architectural & AI Audit Notes](engineering-lab/docs/engineering.md)** · **[Verified GitHub Actions Run](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620)** · **[Audit Unit Tests](engineering-lab/tools/test_audit.py)**

---

## 02 · Interactive Open Source — [Minato](https://github.com/qw1840317740/minato)
`Rust · Axum · SQLite · WebAssembly · HTML5 Canvas Spherical Projection`

An overseas B2B prospect qualification and proposal-governance workspace built for Japanese SMEs exporting regional craft goods (demonstrated with **Arita porcelain** and **Yame matcha**). Both the multi-session **Axum + SQLite server** and the **zero-install browser edition** compile from the same Rust domain crate.

**[Launch Live Demo (No Sign-In)](https://minato-porcelain.grittyhero4096.chatgpt.site)** · **[Source Repository](https://github.com/qw1840317740/minato)** · **[Offline Single-File Bundle (ZIP)](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · **[Sample Sales Handoff PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf)** · **[18 Rust Integration Tests](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)**

[![Minato · Overseas B2B sales workspace with Arita porcelain globe atlas and origami crane flight](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

* **Deterministic compliance gate over generative drafting**: Whether drafting via evidence-linked templates or optional OpenAI `gpt-4.1-mini` generation, approval is governed by deterministic Rust rules. Try editing a draft to add `We ship within three days.`—the compliance gate detects an unverified delivery promise and blocks approval. Prospects stating a no-solicitation policy (e.g., *Halcyon Goods*, 82/100 fit score) automatically disable outreach generation.
* **Optimistic concurrency across tabs & runtimes**: `HttpOnly` session isolation with SQLite revision checks (`HTTP 409 Conflict` on stale writes) and `Web Locks API` serialization in the offline WASM build prevent stale handoff sheets from printing if another tab puts a deal on hold.
* **Custom spherical atlas & ECB FX engine**: Projects Natural Earth coastline vectors and great-circle trade routes onto a painted porcelain dish with a 3D fold-animated origami crane (respecting `prefers-reduced-motion`) and pre-rounded ECB reference exchange calculations via Frankfurter v2.

---

## 03 · 3D Web Graphics & Transactional Business Applications

_Production client deliverables (anonymized). Architectural invariants are verified locally against contract harnesses; release metrics come from GitHub Actions production job logs._

![3D Configurator architecture & verified transactional contracts across Next.js, TypeScript, Three.js, Node.js, and PostgreSQL](portfolio/systems-en.png)

* **Renderer-decoupled 3D customization (`Three.js · WebGL · Firebase Hosting`)**: Product SKUs, material swatches, logo UV transforms, and order quantities live in a canonical state store outside the WebGL render loop—verified in Chromium with WebGL both **enabled and force-disabled**, coupled with an automated hash-diff prerender pipeline (**19/20 green main-branch deploys, 93 s median runtime**).
* **Defensive server contracts (`Next.js · TypeScript · Node.js · PostgreSQL · Prisma · Zod`)**: Server-authoritative checkout repricing against stale cart payloads (**6/6 contract checks**), shared-reference B2B bulk inquiries with transactional rollback on SMTP rejection (**3/3 checks**), localized automotive intake pipelines, and human-gated LLM sales drafting desks.

---

## 04 · AI Agent Infrastructure & Verification Philosophy

![Branch Map live HTTP 304 reasoning preview and Whiplash 43-test agent completion gate](portfolio/ai-tooling-en.png)

| Open-Source Tool | Engineering Focus & Direct Code Evidence |
| :--- | :--- |
| **[Branch Map](https://github.com/qw1840317740/branch-map)**<br>`Python · JavaScript · Graphviz` | **Stateful visual reasoning for Codex**: Tracks parallel solution routes, new constraints, and merge conditions on one live canvas. Conditional `ETag` polling returns `HTTP 304` when unchanged, and invalid graph edges reject without overwriting the last valid PNG snapshot.<br>[Reproduce 3 Integration Checks](verification/README.md) · [Browser Polling Client](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [Snapshot & HTTP Server](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [Workflow Example](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md) |
| **[Whiplash](https://github.com/qw1840317740/whiplash)**<br>`Python · Zero Dependencies · CI` | **Deterministic Stop-hook gate for Claude Code & Codex**: Prevents coding agents from halting prematurely on multi-step tasks until `.whiplash/PLAN.md` and verification commands pass. Includes session-ownership regression tests so passive tool listings never hijack unrelated sessions.<br>[Run 43-Test Suite](verification/whiplash.md) · [Session Ownership Logic](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [Regression Test](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [GitHub Actions CI](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml) |

### How I Build with AI in Production
1. **Deterministic boundaries around probabilistic models**: Ledger writes, catalog repricing, compliance blocking, and agent exit conditions are enforced by database constraints, typed schemas, and state machines—never delegated to prompt obedience alone.
2. **Executable proof over unverified claims**: Every critical failure mode—cross-JVM payment contention, out-of-order HTTP responses, WebGL unavailability, or false-positive hook triggers—is backed by a reproducible test harness or CI workflow.
