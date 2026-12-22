# ISLANDO

Full-stack engineer. I build and run business systems: online stores, order and purchasing tools, and internal automation, from the database to production.

**English** · [日本語](README.ja.md) · [简体中文](README.zh.md)

<br>

### Cross-border online store

[![Storefront of the live store, shown with a test account](profile/store.png)](portfolio/commerce/README.en.md)

A live store in three languages with checkout, weight-based international shipping, after-sales claims and a purchasing console that merges demand across open orders. I am its only engineer, from the Vue 3 frontend and Java backend to AWS.

The share of paid orders rose from 28.0% to 43.4% between two consecutive 14-day periods in Nov–Dec 2026. [Case study →](portfolio/commerce/README.en.md)

### Minato

[![Minato: prospect map for Arita porcelain exporters](profile/minato.jpg)](https://minato-porcelain.grittyhero4096.chatgpt.site)

An open-source workspace that helps small Japanese makers find overseas buyers and approve English proposals. One Rust core runs both as an Axum and SQLite server and as an offline WebAssembly app.

[Live demo, no sign-in →](https://minato-porcelain.grittyhero4096.chatgpt.site) · [Source](https://github.com/qw1840317740/minato)

### Payment concurrency lab

[![Lab report: one payment, two workers](profile/payment-lab.png)](engineering-lab/README.en.md)

Two Java processes confirm the same payment over 24 MySQL connections. One ledger row is written and the other 23 attempts replay safely, and a crash mid-transaction recovers cleanly. It runs in CI on synthetic data.

[Source and results →](engineering-lab/README.en.md)

<br>

**Stack** · TypeScript · Vue · React · Next.js · Java · Node.js · Rust · MySQL · PostgreSQL · Redis · Docker · AWS · Google Cloud

I work with AI coding agents every day and review, test and ship what they write. Two small tools I made for that: [Whiplash](https://github.com/qw1840317740/whiplash) and [Branch Map](https://github.com/qw1840317740/branch-map).
