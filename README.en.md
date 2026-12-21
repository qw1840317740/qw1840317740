# ISLANDO · Full-stack web development and AI products

[简体中文](README.md) · [日本語](README.ja.md) · **English**　·　**[One-page portfolio PDF](portfolio/ISLANDO-en.pdf)**

I take online stores, 3D configurators and multilingual quote sites from requirements through frontend and backend development to production and maintenance. I also build order dashboards and AI sales tools.

**AI-assisted cloud operations**　I use AI to help configure servers, deploy websites and troubleshoot issues on Google Cloud and AWS. I also manage DNS, HTTPS and CDN settings and integrate cloud AI services for content processing.

## Cross-border commerce · From a three-language store to fulfillment

`Vue 3 · Java 17 · MySQL · Redis · Docker · AWS Lightsail`

I built and operate this live store, covering the storefront, extensions to a Java backend and AWS operations. Customers shop in Simplified Chinese, Traditional Chinese or English, track deliveries and request support. Operators consolidate purchases by product, then check each order when packing.

**[Explore the storefront, purchasing console and engineering checks](portfolio/commerce/README.en.md)** · [Japanese case study PDF](portfolio/commerce/ec-case-ja.pdf)

[![Storefront, purchasing, checkout and support screens with fictional products and orders](portfolio/commerce/overview-en.png)](portfolio/commerce/README.en.md)

### [Engineering Lab · What happens when 24 workers confirm one payment?](engineering-lab/README.en.md)

In a standalone Java and MySQL experiment, two JVMs used 24 connections to confirm one synthetic payment. The database held one ledger row and one pending event. The suite also covers retries after process death, backup restoration and a catalog index comparison. All data is synthetic.

[GitHub Actions rerun](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [Local run report](engineering-lab/reports/preview.png)

## [Minato](https://github.com/qw1840317740/minato) · Overseas sales workspace for Japanese SMEs

`Rust · Axum · SQLite · WebAssembly`

Rank prospective buyers for Arita porcelain or Yame matcha, inspect the source excerpt and approve an English proposal for handoff. The Axum server and offline demo share the same Rust core. Try adding an unverified delivery promise to see the approval check in action.

**[Live demo (no sign-in)](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [Offline demo ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [Source](https://github.com/qw1840317740/minato) · [Sales handoff PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 Rust tests](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · Overseas sales workspace for Japanese SMEs](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

## Websites and business applications

_Projects are anonymized. Local functional tests used simulated data and services. Deployment times come from GitHub Actions job logs._

### 3D configurator and quote requests

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

Customers choose materials and position an uploaded logo. Quote drafts read their selections independently of the 3D renderer.

I automated prerendering and deployment to Firebase Hosting with GitHub Actions. File hashes determine which assets need uploading, saving manual comparison time and reducing the risk of missing or selecting the wrong files.

> **Browser check**　In Chromium, switching designs and changing quantity updated the quote draft both with WebGL enabled and with it disabled.

> **Deployment results**　As of Dec 14, 2026, 19 of the last 20 deployments triggered by pushes to this site’s main branch succeeded. Median runtime for successful jobs was 93 seconds, excluding queue time.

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
