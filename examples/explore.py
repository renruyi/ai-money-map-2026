#!/usr/bin/env python3
"""Quick starter script to explore the Cashflowing 688 AI products dataset."""
import json
import pathlib

DATA = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data" / "top-ai.json").read_text(encoding="utf-8"))
products = DATA["products"]

print(f"Loaded {len(products)} AI products from {DATA['source']} ({DATA['period']})\n")

print("=== Top 15 AI Products by 6-Month Checkout Visits ===")
for p in products[:15]:
    g = "" if p["growth_apr_sep"] is None else f"{p['growth_apr_sep'] * 100:+6.0f}%"
    print(f"#{p['ai_rank']:>2}  {p['domain']:22} {p['visits_6mo']:>10,}  {g:>7}  {p['primary_checkout']:16}  {p['niche']}")

with_series = [p for p in products if p.get("monthly_series_apr_sep")]
apr_all = sum(p["monthly_series_apr_sep"][0] for p in with_series)
sep_all = sum(p["monthly_series_apr_sep"][5] for p in with_series)
top1 = with_series[0]
apr_ex1 = apr_all - top1["monthly_series_apr_sep"][0]
sep_ex1 = sep_all - top1["monthly_series_apr_sep"][5]

print("\n=== The Concentration Shock ===")
print(f"All {len(with_series)} AI products (Apr -> Sep): {(sep_all / apr_all - 1) * 100:+.1f}%")
print(f"Excluding #1 ({top1['domain']}):          {(sep_ex1 / apr_ex1 - 1) * 100:+.1f}%")
