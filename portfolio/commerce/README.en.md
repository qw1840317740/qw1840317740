# Cross-border commerce · When a payment is still pending

[简体中文](README.md) · [日本語](README.ja.md) · **English**　/　[Japanese case study PDF](ec-case-ja.pdf) · [Profile](../../README.en.md)

I run a multilingual storefront and maintain its payment integration, order tools and AWS deployment. A shopper can return from the payment provider before the store receives confirmation. Asking them to pay again at that point risks a duplicate charge.

## Checking the order before suggesting a retry

![Vue storefront through Caddy to Java, with notifications and status queries between Java and the payment provider](architecture-en.png)

- **Confirmation.** I extended an existing Java framework to verify payment notifications and check the currency and amount. When an order is still pending on return, the frontend asks the server to check with the provider.
- **Exceptions.** The server handles repeated notifications for a transaction once. If a second transaction pays the same order, or payment arrives after cancellation, it flags the case for refund review and alerts the operator.
- **Operations.** I built the storefront in Simplified Chinese, Traditional Chinese and English. I added purchasing and reconciliation tools to the admin console and automated backups and access log ingestion on AWS Lightsail with Docker.

## Four checks against the storefront

I ran the Vue frontend locally in Chromium with simulated API responses. The screenshots show fictional orders and products with amounts masked. I reviewed the server implementation separately. No live payment was made.

| Scenario | Observed behavior |
| --- | --- |
| Order history | Pending and paid orders offer different actions |
| First visit to payment | No return-status query runs. Help stays collapsed |
| Payment confirmed on the second check | The order advances to awaiting shipment and payment help disappears |
| Still pending after six checks | Help opens. Contacting support fills an empty draft with the order reference and leaves it unsent |

[Enlarge the order history](list.png)

| Checking payment status | Confirmed, awaiting shipment |
| --- | --- |
| ![Checking](checking.png) | ![Awaiting shipment](confirm.png) |

**Support draft when confirmation is still pending**

<img src="draft.png" width="425" alt="Unsent support draft with fictional order TEST-A1">

## Assessing the change

The processor also identified issuer restrictions on some cross-border payments. On December 11, I added guidance on contacting the card issuer. The next step is to measure retries and completed payments after shoppers see the guidance, using the same observation window for each order.

![Operating metrics and anonymized order history](overview-en.png)

Comparing November 16–29 with November 30–December 13, 2026, order volume rose **112%**, new registrations rose **65.5%** and the share of orders paid went from **28.0% to 43.4%**. Most of the second period preceded the guidance. The 15.4 percentage point difference cannot be attributed to that release.

Source data comes from weekly production summaries as of noon JST on December 14, 2026. I divided all paid orders in each 14-day cohort by all orders created in that cohort. Each period had fewer than 100 orders. Paid orders include subsequent refunds. The denominator includes orders with no payment attempt, so the metric cannot measure processor approval rates.
