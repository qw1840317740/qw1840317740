# Cross-border commerce · From a three-language store to fulfillment

**English** · [日本語](README.ja.md) · [简体中文](README.md)　/　**[Case study PDF (EN)](ec-case-en.pdf)** · [日本語 PDF](ec-case-ja.pdf) · [中文 PDF](ec-case-zh.pdf) · [Back to Profile](../../README.md)

I built and operate this live store, covering the storefront, extensions to a Java backend and AWS operations. Customers shop in Simplified Chinese, Traditional Chinese or English, track deliveries and request support. Operators consolidate purchases by product, then check each order when packing.

**My scope** covers the Vue 3 store and admin interface, extensions to the Yudao Java framework, payments, international shipping, support, search visibility and AWS operations.

![Storefront showing category links, a banner, purchasing guidance and ranked products](store.png)

> These are local captures of the store frontend and its purchasing component running in isolation. I used fictional stationery and orders, replaced branding, promotional art and some copy, and masked amounts. The operating metrics at the end come from production summaries.

## Shopping and order management

| Product details | Cart |
| --- | --- |
| ![Product specifications and billable shipping weight](detail.png) | <img src="cart.png" width="280" alt="Cart after a quantity change"> |
| Shoppers can check specifications and billable weight. | The cart updates the total item count when quantities change. |

![Checkout identifying missing recipient, phone and address information](checkout.png)

**Checkout.** The frontend requests a fresh quote when products or coupons change, showing merchandise, international shipping and fees separately. The screenshot shows the fields highlighted after submitting an empty form.

| Account and tracking | After-sales support |
| --- | --- |
| ![Order actions by status](list.png) | <img src="returns.png" width="290" alt="An issue form highlighting missing details and evidence information"> |
| Shoppers filter orders by status and track shipments after dispatch. | They select an item, quantity and issue type. The form flags missing details and asks how evidence will be supplied. |

## How the operator fulfills an order

**Reconcile payment → Consolidate items → Pack by order → Record dispatch → Track and support**

![The purchasing console groups products across orders while preserving order references, progress and stock](purchase.png)

When orders share a product, the buyer needs one total to purchase. The packer needs the breakdown by customer order. I built both views over the same line items.

- **Purchasing.** The console groups items awaiting shipment. Orders on hold remain visible but stay out of the total. The first fictional row shows three items required and two sourced, leaving one to purchase.
- **Packing and dispatch.** The operator checks progress by order and prints packing details. Customers can edit delivery information before processing starts and see dispatch photos and tracking information afterward.
- **Reconciliation.** Staff record purchase sources and receipts and reconcile expenses and incoming payments. A second payment for an order or payment after cancellation is flagged for refund review.

## Architecture and engineering decisions

![Vue store and admin interface, Caddy, Java services, payment provider, storage and scheduled tasks](architecture-en.png)

| Problem | Implementation | Evidence |
| --- | --- | --- |
| Search engines need the correct language version | Prerender product, category and article pages, generate a sitemap and specify canonical URLs and hreflang alternates. | Reviewed the generator and job schedule. Search ranking impact was not measured. |
| An old quote can arrive after the cart changes | Sequence quote requests and accept only the latest response. | I delayed the first response until the second arrived. The latest quote remained on screen. |
| Confirmation can lag behind checkout | Verify the notification signature, currency and amount on the server. Query the provider for pending orders on return. | With simulated responses, confirmation on check two advanced the order to shipment. Six pending checks opened help. |
| A purchasing update can fail to save | Update the display immediately, then reload authoritative records on failure. | I simulated a failed write and observed the original progress return. Held orders stayed out of totals and completed items were not resubmitted. |
| Recurring operations take time | Run Docker services behind Caddy HTTPS and schedule database and file backups, log ingestion, thumbnails and unpaid order reminders. | Reviewed the task configuration and how access logs record referral sources and crawler labels. |

<details>
<summary>Payment status and support screens</summary>

| Checking payment status | Confirmed, awaiting shipment |
| --- | --- |
| ![Checking](checking.png) | ![Awaiting shipment](confirm.png) |

Help starts collapsed. If payment remains pending, opening support fills an empty draft with the order reference. The shopper controls when to send it.

<img src="draft.png" width="430" alt="Unsent support draft with a fictional order reference">

</details>

**Scope of verification.** I ran the Vue frontend in Chromium locally with simulated API responses and mounted the purchasing component separately. Server-side payment handling, prerendering and scheduled tasks were reviewed in code and configuration. No production order or payment was touched.

## Operating results

![Changes in the share of paid orders, order volume and registrations over two consecutive 14-day periods](growth-en.png)

The processor identified issuer restrictions on some international payments. On December 11, I added instructions for contacting the card issuer.

Comparing November 16–29 with November 30–December 13, 2026, order volume rose **112%**, new registrations rose **65.5%** and the share of orders paid went from **28.0% to 43.4%**. Most of the second period preceded the guidance. The 15.4 percentage point difference cannot be attributed to that release.

Source data comes from weekly production summaries as of noon JST on December 14, 2026. I divided all paid orders in each 14-day cohort by all orders created in that cohort. Paid orders include subsequent refunds. The denominator includes orders with no payment attempt, so the metric cannot measure processor approval rates.

## Independent experiment with synthetic data

**[Engineering Lab · What happens when 24 workers confirm one payment?](../../engineering-lab/README.en.md)**

In a standalone Java and MySQL experiment, two JVMs used 24 connections to confirm one synthetic payment. The database held one ledger row and one pending event. The suite also covers retries after process death, backup restoration and a catalog index comparison. All data is synthetic.

[Source and reproduction steps](../../engineering-lab/README.en.md) · [GitHub Actions rerun](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620)
