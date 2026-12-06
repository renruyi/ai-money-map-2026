# The AI Money Map 2026 — 1B+ Checkout Visits Across 688 AI Products

> Open dataset & charts from **[Cashflowing.app](https://cashflowing.app/en/case-study)** — tracing **1.04 billion** referral visits across **15 hosted checkout pages** (`checkout.stripe.com`, `buy.stripe.com`, `paypal.com`, `buy.paddle.com`, `polar.sh`, `lemonsqueezy.com`, `creem.io`, `checkout.dodopayments.com`, `gumroad.com`, `checkout.shopify.com`, etc.) back to **22,010 websites** and **688 AI products** (Apr–Sep 2026).

![AI Checkout Growth: +13.6% Total vs +0.7% Without #1](charts/01-ai-boom-flatline-en.png)

## Fresh Update — October 2026 Checkout Shake-Up (Pulled Dec 6, 2026)

![October 2026 Shake-Up: ElevenLabs retook #1](charts/06-october-2026-shakeup-en.png)

- **ElevenLabs retook #1 in October:** surged **+90.3% MoM** to **2.34M** checkout visits, edging past **Higgsfield** (**2.13M**, +1.8% MoM).
- **October AI movers:** **Kling** (+33.3% MoM to 499K, passing Runway), **Tripo3D** (+60.0% MoM to 406K, closing in on Meshy's 425K), **Fal.ai** (+11.8% to 515K), **OpenArt** (+9.6% to 522K), **GPTZero** (+18.9%), **Kimi** (+11.3%).
- **Payment processors in October:** **Stripe Checkout** hit **43.92M** (+2.2% MoM), **Stripe Payment Links** jumped **+19.9% MoM** (3.62M), **Paddle** surged **+43.8% MoM** (+51.4% May→Oct), and **Dodo Payments** jumped **+36.8% MoM** (+159.8% May→Oct to 250K).
- Full October JSON feed: `data/october-2026.json` / `https://cashflowing.app/api/october-2026.json`

## Key Findings (Apr–Sep 2026 Full 22,010-Site Baseline)

1. **Remove #1, and AI checkout growth drops from +13.6% to +0.7%:** Across all 688 AI products, monthly checkout visits rose +13.6% from April to September 2026. Remove `#1` ([higgsfield.ai](https://cashflowing.app/en/sites/higgsfield.ai), which surged 118× from 17.7K to 2.09M/mo), and the other **687 AI products combined grew +0.7%**. More AI apps shrank (**365**) than grew (**273**).
2. **Small beat big 2.5×:** **51.8%** of smaller AI products (<5K checkout visits/mo) grew vs. only **21.0%** of larger incumbents.
3. **Niche divergence:**
   - **Surging:** 3D generation (**+113.1%**), Agents & automation (**+89.7%**), Model APIs & inference (**+45.5%**), Video & image (**+30.1%**).
   - **Contracting:** Marketing & SEO (**-34.2%**), Productivity & meetings (**-29.1%**), Writing & detection (**-17.9%**), Voice & audio (**-13.4%**), Coding agents (**-5.6%**).
4. **Stripe still owns AI:** **80.1%** of AI products primarily use Stripe vs. **24.0%** of non-AI websites.

![AI Niche Growth](charts/02-niche-winners-losers-en.png)

## Direct Data Downloads (Free, CC BY 4.0)

- **CSV (688 AI products):** `https://cashflowing.app/dl/ai-products-688.csv`
- **JSON API (CORS enabled):** `https://cashflowing.app/api/top-ai.json`
- **Interactive Ranking (22,010 sites):** https://cashflowing.app/en/ranking
- **Head-to-Head Checkout Comparison Tool:** https://cashflowing.app/en/vs
- **Full Case Study & Methodology:** https://cashflowing.app/en/case-study

## Quick Start (Python)

```python
import pandas as pd

df = pd.read_csv("https://cashflowing.app/dl/ai-products-688.csv")
print(df.head(15)[["ai_rank", "domain", "niche", "visits_6mo", "growth_apr_sep", "primary_checkout"]])
```

## Live Embeddable Rank Badges

Any ranked company can embed a live SVG rank badge in its README or website footer:

```markdown
[![Higgsfield on Cashflowing](https://cashflowing.app/badge/higgsfield.ai.svg)](https://cashflowing.app/en/sites/higgsfield.ai)
```

## Caveats & Methodology

- Checkout referral visits are directional Similarweb traffic estimates to hosted checkout pages (Apr–Sep 2026), **not audited revenue**.
- Renewals do not visit checkout pages; this measures new-purchase / upgrade intent.
- Products using embedded payment forms (e.g., Stripe Elements on their own domain) or mobile IAP (App Store / Google Play) are under-counted or excluded.

## Citation & License

Dataset licensed under **CC BY 4.0** — attribution with a link to [cashflowing.app](https://cashflowing.app) required.
