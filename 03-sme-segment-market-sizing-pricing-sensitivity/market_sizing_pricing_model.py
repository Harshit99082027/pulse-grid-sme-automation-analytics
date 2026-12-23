"""
SME Segment Market Sizing and Pricing Sensitivity Model (SIMULATED DATA)
Pulse Grid Founder's Office project. Firm counts, digital readiness and
conversion rates are simulated assumptions with a fixed seed, built to
demonstrate method. No real registry or company data is used.
"""
import csv
import math
import os
import random

SEED = 20261225
random.seed(SEED)
OUT = os.path.dirname(os.path.abspath(__file__))

# Simulated addressable SME counts by segment and city tier, digital
# readiness (share with cloud tools + a named ops owner), pain intensity
# (1-5) and willingness-to-pay anchor (INR/month).
SEGMENTS = {
    "Retail and trading":      dict(firms=185000, readiness=0.42, pain=4.2, wtp=3999),
    "Manufacturing":           dict(firms=92000,  readiness=0.48, pain=4.5, wtp=5999),
    "Professional services":   dict(firms=118000, readiness=0.66, pain=3.8, wtp=4999),
    "Healthcare clinics":      dict(firms=64000,  readiness=0.38, pain=4.0, wtp=4499),
    "Logistics":               dict(firms=47000,  readiness=0.51, pain=4.4, wtp=5499),
    "Education institutes":    dict(firms=58000,  readiness=0.45, pain=3.5, wtp=3499),
}
TIERS = {"Tier 1 metros": 0.46, "Tier 2 cities": 0.34, "Tier 3 and smaller": 0.20}
TIER_READINESS_ADJ = {"Tier 1 metros": 1.15, "Tier 2 cities": 0.95, "Tier 3 and smaller": 0.72}
BASE_PRICE = 4999  # simulated INR/month reference price
PRICE_POINTS = [1499, 2499, 3999, 4999, 5999, 8999]

def write_csv(name, data, fields):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(data)

# TAM / SAM / SOM by segment x tier (simulated)
# TAM: all firms at base price. SAM: digitally ready firms only.
# SOM (3-year obtainable): SAM x penetration by pain/readiness score.
rows = []
for seg, p in SEGMENTS.items():
    for tier, share in TIERS.items():
        firms = round(p["firms"] * share * random.uniform(0.97, 1.03))
        readiness = min(0.92, p["readiness"] * TIER_READINESS_ADJ[tier])
        sam_firms = round(firms * readiness)
        penetration = 0.004 + 0.0035 * (p["pain"] - 3) + 0.004 * readiness  # simulated
        som_firms = round(sam_firms * penetration)
        rows.append(dict(
            data_type="simulated", segment=seg, city_tier=tier,
            simulated_sme_count=firms,
            digital_readiness_pct=round(readiness * 100, 1),
            tam_inr_crore_per_year=round(firms * BASE_PRICE * 12 / 1e7, 1),
            sam_firms=sam_firms,
            sam_inr_crore_per_year=round(sam_firms * BASE_PRICE * 12 / 1e7, 1),
            som_3yr_firms=som_firms,
            som_3yr_arr_inr_crore=round(som_firms * BASE_PRICE * 12 / 1e7, 2),
            pain_intensity_1_to_5=p["pain"],
        ))
write_csv("tam_sam_som_by_segment_tier.csv", rows, list(rows[0].keys()))

seg_summary = []
for seg in SEGMENTS:
    sub = [r for r in rows if r["segment"] == seg]
    seg_summary.append(dict(
        data_type="simulated", segment=seg,
        simulated_sme_count=sum(r["simulated_sme_count"] for r in sub),
        tam_inr_crore_per_year=round(sum(r["tam_inr_crore_per_year"] for r in sub), 1),
        sam_inr_crore_per_year=round(sum(r["sam_inr_crore_per_year"] for r in sub), 1),
        som_3yr_firms=sum(r["som_3yr_firms"] for r in sub),
        som_3yr_arr_inr_crore=round(sum(r["som_3yr_arr_inr_crore"] for r in sub), 2),
    ))
seg_summary.sort(key=lambda r: -r["som_3yr_arr_inr_crore"])
for rank, r in enumerate(seg_summary, 1):
    r["focus_rank"] = rank
write_csv("segment_focus_ranking.csv", seg_summary,
          ["focus_rank"] + [k for k in seg_summary[0] if k != "focus_rank"])

# Pricing sensitivity: simulated trial-to-paid conversion decays
# exponentially as price moves above each segment's willingness-to-pay
# anchor. High-pain segments decay slower (less price sensitive), which
# creates an interior revenue-maximising price per segment.
pricing = []
for seg, p in SEGMENTS.items():
    decay = 0.90 if p["pain"] >= 4.2 else 1.30
    base_conv = 0.11 + 0.015 * (p["pain"] - 3.5)  # conversion at WTP anchor
    sam_firms = sum(r["sam_firms"] for r in rows if r["segment"] == seg)
    for price in PRICE_POINTS:
        conv = min(0.45, base_conv * math.exp(-decay * (price / p["wtp"] - 1)))
        # Simulated reachable trials per year: 2% of SAM (outbound + inbound)
        trials = sam_firms * 0.02
        customers = trials * conv
        arr = customers * price * 12
        pricing.append(dict(
            data_type="simulated", segment=seg,
            price_inr_per_month=price,
            price_decay_factor=decay,
            trial_to_paid_conversion_pct=round(conv * 100, 1),
            simulated_customers_per_year=round(customers, 0),
            simulated_arr_inr_crore=round(arr / 1e7, 2),
        ))
write_csv("pricing_sensitivity.csv", pricing, list(pricing[0].keys()))

# Revenue-maximising price per segment and blended
best = []
for seg in SEGMENTS:
    sub = [r for r in pricing if r["segment"] == seg]
    top = max(sub, key=lambda r: r["simulated_arr_inr_crore"])
    at_base = [r for r in sub if r["price_inr_per_month"] == BASE_PRICE][0]
    best.append((seg, top, at_base))

total_tam = sum(r["tam_inr_crore_per_year"] for r in rows)
total_sam = sum(r["sam_inr_crore_per_year"] for r in rows)
total_som_firms = sum(r["som_3yr_firms"] for r in rows)
total_som = sum(r["som_3yr_arr_inr_crore"] for r in rows)
tier_sam = {t: sum(r["sam_inr_crore_per_year"] for r in rows if r["city_tier"] == t) for t in TIERS}

print("SIMULATED DATA - fixed seed", SEED)
print(f"Simulated SME universe: {sum(r['simulated_sme_count'] for r in rows):,} firms")
print(f"TAM INR {total_tam:,.1f} crore/yr; SAM INR {total_sam:,.1f} crore/yr "
      f"({100*total_sam/total_tam:.1f}% of TAM)")
print(f"3-year SOM: {total_som_firms:,} firms, INR {total_som:.2f} crore ARR")
print("SAM by tier:", {t: round(v, 1) for t, v in tier_sam.items()},
      "Tier1 share %", round(100 * tier_sam["Tier 1 metros"] / total_sam, 1))
print("Segment focus ranking by SOM ARR:")
for r in seg_summary:
    print(f"  {r['focus_rank']}. {r['segment']}: TAM {r['tam_inr_crore_per_year']:,.1f}cr, "
          f"SAM {r['sam_inr_crore_per_year']:,.1f}cr, SOM {r['som_3yr_firms']:,} firms / "
          f"INR {r['som_3yr_arr_inr_crore']:.2f}cr ARR")
print("Revenue-maximising simulated price by segment vs INR 4,999 base:")
for seg, top, at_base in best:
    print(f"  {seg}: best INR {top['price_inr_per_month']}/mo "
          f"(conv {top['trial_to_paid_conversion_pct']}%, ARR INR {top['simulated_arr_inr_crore']:.2f}cr) "
          f"vs base ARR INR {at_base['simulated_arr_inr_crore']:.2f}cr")
blended = {}
for price in PRICE_POINTS:
    blended[price] = round(sum(r["simulated_arr_inr_crore"] for r in pricing
                               if r["price_inr_per_month"] == price), 2)
print("Blended simulated ARR by uniform price (INR crore):", blended)
