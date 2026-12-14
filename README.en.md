# FAN SHIJUN (樊仕駿) · I build business systems with AI coding agents

[简体中文](README.md) · [日本語](README.ja.md) · **English**　·　**[Resume](resume/RESUME.en.md)** · [One-page portfolio PDF](portfolio/ISLANDO-en.pdf)

Saitama, Japan · 中文 / 日本語 / English · Vocational college diploma in International Information Studies (Senmonshi) · Currently responsible for AI adoption, web, ERP and business automation at a company in Saitama (used cars and B2B)

I turn business problems into systems that run and can be checked. I set the requirements and the definition of done, have AI coding agents (Codex, Claude Code) implement them, and verify the result with tests and real data before it goes into production. I have built and operated online stores, quote request flows, order dashboards and AI sales tools. On my own, I built MemeScope, a decision-support system for on-chain market data, and started Qarura, a perfume packaging business.

**AI-assisted cloud operations**　I use AI to help configure servers, deploy websites and troubleshoot issues on Google Cloud and AWS. I also manage DNS, HTTPS and CDN settings and integrate cloud AI services for content processing.

## How I work

1. **Write the spec and the definition of done first.** Before starting, I decide what counts as finished and which numbers will prove it.
2. **Agents write the code, I make the calls.** I accept agent-written code only after tests, real data and logs confirm it. Anything I cannot confirm is recorded as unverified.
3. **Keep a decision log.** MemeScope's policy changes are appended to a decision log, so another agent or another computer can pick the work up. [Whiplash](https://github.com/qw1840317740/whiplash) is the completion checker I built for this way of working.

## MemeScope · Decision support for on-chain market data (personal project, private code)

`Python 3.12 · Node.js · SQLite · systemd · nginx · Solana · Jupiter API`

MemeScope tracks wallet trades on Solana and tests copy-trading strategies on a simulated ledger. **It never signs or broadcasts real transactions.** I own the design and the decisions; AI coding agents wrote most of the code.

- **Operations**　A Python server and a Node.js transaction parser run on a VPS under systemd and nginx. Scheduled reports and notifications run from server-side timers.
- **No guessed prices**　Trades are parsed with the open-source solana-dex-parser, first run side by side with the existing parser. Trades it cannot parse are recorded as unparsed instead of being given a guessed price.
- **External API control**　All sell-quote requests go through one prioritized queue, rate-limited to 80% of the provider's published limit.
- **Verify before switching**　A strategy change goes live only after out-of-sample validation, a comparison with the current baseline and human approval.
- **Tests**　As of Nov 5, 2026, all 944 tests passed on the VPS.

## [Qarura](https://qarurapack.com/) · Perfume packaging for Gulf brands (my own business)

`Three.js · WebGL · GitHub Actions · Firebase Hosting · English / Arabic`

Qarura supplies custom bottle and gift box sets, from 100 sets, to small fragrance brands in the UAE, Saudi Arabia and the rest of the Gulf. I run it end to end, from the website to finding customers.

- **3D studio**　Brands upload a logo and position it on the bottle and box. Quote drafts read their selections independently of the 3D renderer.
- **Automated deployment**　GitHub Actions prerenders the site and publishes it to Firebase Hosting through keyless authentication (Workload Identity Federation). File hashes decide which assets to upload, avoiding missing or wrong files.
- **Finding customers**　With AI agents, I built a list of 535 prospective brands and am running email outreach.

> **Browser check**　In Chromium, switching designs and changing quantity updated the quote draft both with WebGL enabled and with it disabled.

> **Deployment results**　As of Dec 14, 2026, 19 of the last 20 deployments triggered by pushes to the main branch succeeded. Median runtime for successful jobs was 93 seconds, excluding queue time.

## Cross-border store in production

`Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail`

I built and operate a multilingual storefront, including payment integration, reconciliation and AWS deployment. When shoppers return from checkout with an order still pending, the server checks with the provider. If payment remains unconfirmed, shoppers can open a support draft with the order reference already filled in.

**[Architecture, payment investigation and four UI checks](portfolio/commerce/README.en.md)** · [Japanese case study PDF](portfolio/commerce/ec-case-ja.pdf)

[![Paid order share rose from 28.0% to 43.4%. Order history uses fictional data.](portfolio/commerce/overview-en.png)](portfolio/commerce/README.en.md)

## [Minato](https://github.com/qw1840317740/minato) · Overseas sales workspace for Japanese SMEs

`Rust · Axum · SQLite · WebAssembly`

Rank prospective buyers for Arita porcelain or Yame matcha, inspect the source excerpt and approve an English proposal for handoff. The Axum server and offline demo share the same Rust core. Try adding an unverified delivery promise to see the approval check in action.

**[Offline demo ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · [Source](https://github.com/qw1840317740/minato) · [Sales handoff PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 Rust tests](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · Overseas sales workspace for Japanese SMEs](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://github.com/qw1840317740/minato)

## Websites and business applications

_Projects are anonymized. Local functional tests used simulated data and services._

### Online store and order management

`Next.js · TypeScript · React`

I built search, wishlists, checkout and order management. To handle stale cart prices, the server looks up current prices and calculates totals using quantities, shipping, tax and discounts.

> **Order API · 6 checks passed**　With a cart price of 900 and a catalog price of 1,200, two units produced a subtotal of 2,400. An empty cart, missing product, missing session or unverified account produced no order writes.

### B2B wholesale platform

`JavaScript · Node.js · PostgreSQL`

I connected a brand catalog and saved products to a bulk quote form. Staff can match the confirmation shown to the customer with their notification email using a shared reference.

> **Inquiry API · 3 checks passed**　The references matched on success. When the mail service rejected a message, the API requested a rollback and returned an error. Invalid email addresses triggered neither database nor mail calls.

### Multilingual automotive services site

`Next.js · next-intl · Prisma · Zod`

I localized pages with next-intl, validated purchase requirements with Zod and saved inquiries through Prisma. Staff receive email alerts and track quote and confirmation status in a dashboard.

### AI sales workspace

`Next.js · TypeScript · PostgreSQL · LLM API`

I combined prospect search, website research, fit scoring and email drafting. Sales staff can request revisions, review each draft and decide whether to send it.

## Engineering work you can verify

| [Branch Map](https://github.com/qw1840317740/branch-map) · Live preview | [Whiplash](https://github.com/qw1840317740/whiplash) · Local test report |
| :--- | :--- |
| ![Quote planning with sample data](portfolio/branch-map.png) | ![43 tests passed, plus a simulated Stop hook walkthrough](portfolio/whiplash.png) |
| Quote planning with sample data · [Source and reproduction steps](verification/) | 43 tests passed, plus a simulated Stop hook walkthrough · [Run the suite](verification/whiplash.md) |

### [Branch Map](https://github.com/qw1840317740/branch-map)

I built a live preview for a discussion map with Python and JavaScript. The server returns HTTP 304 for unchanged content. Edits produce new snapshots and invalid edges leave the last good preview intact.

[Reproduce 3 checks](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [Browser client](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [Renderer and HTTP server](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [Walkthrough](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

I built a completion checker for Claude Code and Codex. To avoid interrupting unrelated sessions, regression tests distinguish an automatically listed tool description from a real invocation.

[Session logic](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [Regression test](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI history](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
