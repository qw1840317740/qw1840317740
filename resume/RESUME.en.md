# Resume

**FAN SHIJUN (樊仕駿)**　Saitama, Japan · GitHub [qw1840317740](https://github.com/qw1840317740)

[简体中文](RESUME.zh.md) · [日本語](RESUME.ja.md) · **English** · [Word version](RESUME.en.docx) · [GitHub profile](../README.en.md)

## Summary

I turn business problems into working systems with AI coding agents (Codex, Claude Code). I set the requirements and the definition of done, have agents implement them, and verify the result with tests and real data before it goes live. I currently handle AI adoption, web development, ERP and business automation at a company in Saitama. On my own, I designed and run MemeScope, a decision-support system for on-chain market data, and started Qarura, a perfume packaging business for Gulf brands.

## Experience

**Company in Saitama, Japan (name withheld)**　Current

- Responsible for AI adoption, web development, ERP and business automation, supporting the used-car and B2B business.
- Use AI to configure servers, deploy and troubleshoot on Google Cloud and AWS; manage DNS, HTTPS and CDN.

## Selected projects

**MemeScope**　Decision support for on-chain market data (personal project)

- Tracks wallet trades on Solana and tests copy-trading strategies on a simulated ledger. It never signs or broadcasts real transactions.
- I own the design and decisions; AI coding agents wrote most of the code. A decision log and handoff documents let another agent or computer resume the work.
- A Python 3.12 server and a Node.js transaction parser run on a VPS under systemd and nginx. Sell-quote API calls share one prioritized queue capped at 80% of the provider's limit.
- Trades that cannot be parsed are recorded as unparsed, never given a guessed price. Strategy changes need out-of-sample validation, a baseline comparison and human approval. All 944 tests passed on the VPS as of Nov 5, 2026.

**Qarura**　Perfume packaging for Gulf brands (my own business, [qarurapack.com](https://qarurapack.com/))

- Custom bottle and gift box sets from 100 sets for small fragrance brands. Built the English and Arabic website.
- A Three.js 3D studio lets brands place a logo on the bottle and box, preview it and go straight to a quote request.
- GitHub Actions deploys to Firebase Hosting with keyless authentication. As of Dec 14, 2026, 19 of the last 20 deployments succeeded, with a median runtime of 93 seconds.
- Built a list of 535 prospective brands with AI agents and am running email outreach.

**Cross-border online store** (in production)　Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail

- Payment integration, reconciliation and AWS deployment for a multilingual store. Pending orders are checked with the payment provider when shoppers return from checkout; if payment stays unconfirmed, shoppers can contact support with the order reference filled in.
- The share of paid orders rose from 28.0% to 43.4%. [Case study](../portfolio/commerce/README.en.md)

**Minato**　Overseas sales workspace for Japanese SMEs (public, Rust · Axum · SQLite · WebAssembly)

- Covers buyer ranking, English proposal approval and handoff to sales. Server and offline versions share one Rust core, with 18 tests. [Source](https://github.com/qw1840317740/minato)

**Other work**

- Online store and order management (Next.js · TypeScript), B2B wholesale platform (Node.js · PostgreSQL), multilingual automotive services site (Next.js · next-intl · Prisma), AI sales workspace (Next.js · LLM API).
- Public tools: [Whiplash](https://github.com/qw1840317740/whiplash) (completion checker for Claude Code and Codex, 43 tests, CI) and [Branch Map](https://github.com/qw1840317740/branch-map) (live preview for discussion maps).

## Skills

- **AI development**　Codex, Claude Code, agent skills and hooks, LLM APIs in business workflows
- **Languages**　TypeScript, JavaScript, Python, Java, Rust
- **Frameworks**　Vue 3, React, Next.js, Node.js, Axum, Three.js
- **Data**　MySQL, PostgreSQL, SQLite, Redis, Prisma
- **Infrastructure**　AWS (Lightsail), Google Cloud, Firebase Hosting, Docker, GitHub Actions, systemd, nginx

## Education

Vocational college (senmon gakko), Department of International Information Studies, Senmonshi diploma

## Languages

Chinese, Japanese, English
