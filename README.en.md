# ISLANDO · Full-stack web development and AI products

[简体中文](README.md) · [日本語](README.ja.md) · **English**　·　**[One-page portfolio PDF](portfolio/ISLANDO-en.pdf)**

I build online stores, 3D product configurators and multilingual quote sites, along with order dashboards and AI sales tools. I handle requirements, interface design, APIs, data processing, deployment and maintenance. Several sites are in production today.

| [Branch Map](https://github.com/qw1840317740/branch-map) · Live preview | [Whiplash](https://github.com/qw1840317740/whiplash) · Local test report |
| :--- | :--- |
| ![Quote planning with sample data](portfolio/branch-map.png) | ![43 tests passed, plus a simulated Stop hook walkthrough](portfolio/whiplash.png) |
| Quote planning with sample data · [Source and reproduction steps](verification/) | 43 tests passed, plus a simulated Stop hook walkthrough · [Run the suite](verification/whiplash.md) |

## Websites and business applications

_These cases are anonymized. Local checks used synthetic data and test doubles for database calls, email delivery and order storage._

### Online store and order management

`Next.js · TypeScript · React`

I built search, wishlists, checkout and order management. To handle stale cart prices, the server looks up current prices and calculates totals using quantities, shipping, tax and discounts.

> **Order API · 6 checks passed**　With a cart price of 900 and a catalog price of 1,200, two units produced a subtotal of 2,400. An empty cart, missing product, missing session or unverified account produced no order writes.

### 3D configurator and quote requests

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

Customers choose materials, upload a logo and drag it into place. I kept selections independent of the renderer so quote drafts can read them directly. I automated deployment with GitHub Actions.

> **Browser check**　In Chromium, switching designs and changing quantity updated the quote draft both with WebGL enabled and with it disabled.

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

### [Branch Map](https://github.com/qw1840317740/branch-map)

I built a live preview for a discussion map with Python and JavaScript. The server returns HTTP 304 for unchanged content. Edits produce new snapshots and invalid edges leave the last good preview intact.

[Reproduce 3 checks](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [Browser client](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [Renderer and HTTP server](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [Walkthrough](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

I built a completion checker for Claude Code and Codex. To avoid interrupting unrelated sessions, regression tests distinguish an automatically listed tool description from a real invocation.

[Session logic](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [Regression test](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI history](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
