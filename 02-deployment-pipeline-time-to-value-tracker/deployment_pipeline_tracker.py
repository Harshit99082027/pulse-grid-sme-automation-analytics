"""
Deployment Pipeline and Time-to-Value Tracker (SIMULATED DATA)
Pulse Grid Founder's Office project. All deployment records are simulated
with a fixed seed for method demonstration. No real client data is used.
"""
import csv
import math
import os
import statistics
from collections import Counter, defaultdict
import random

SEED = 20261224
random.seed(SEED)
OUT = os.path.dirname(os.path.abspath(__file__))

# Simulated median stage durations in calendar days (lognormal spread)
STAGES = {
    "Discovery": 4, "Proposal": 5, "Contracting": 5, "Data access": 7,
    "Integration": 9, "UAT": 5, "Go-live": 2,
}
DELAY_REASONS = {
    "Client data access pending": 0.30,
    "Third-party API or tool limits": 0.18,
    "Client approver unavailable": 0.16,
    "Scope change mid-build": 0.14,
    "Internal implementation queue": 0.12,
    "No material delay": 0.10,
}
SEGMENTS = ["Retail and trading", "Manufacturing", "Professional services",
            "Healthcare clinics", "Logistics", "Education institutes"]
USE_CASES = ["Invoice processing", "Lead follow-up and CRM",
             "Inventory reconciliation", "Support ticket triage",
             "Payroll and HR operations", "Sales reporting"]

def lognormal_days(median, sigma=0.45):
    return max(1, round(random.lognormvariate(math.log(median), sigma)))

rows = []
for i in range(1, 421):
    reason = random.choices(list(DELAY_REASONS), weights=list(DELAY_REASONS.values()))[0]
    # Delay reason inflates the stage it typically blocks (simulated)
    inflate = {"Client data access pending": ("Data access", 2.1),
               "Third-party API or tool limits": ("Integration", 1.9),
               "Client approver unavailable": ("UAT", 2.0),
               "Scope change mid-build": ("Integration", 1.6),
               "Internal implementation queue": ("Discovery", 1.8),
               "No material delay": (None, 1.0)}[reason]
    days = {}
    for stage, med in STAGES.items():
        d = lognormal_days(med)
        if stage == inflate[0]:
            d = round(d * inflate[1])
        days[stage] = d
    ttv = sum(days.values())  # discovery start to go-live
    acv = random.choice([59988, 71988, 95988, 119988, 143988])  # simulated INR/yr
    adoption_30d = min(98, max(25, random.gauss(84 - max(ttv - 40, 0) * 0.35, 11)))
    rows.append(dict(
        record_id=f"SIM-{i:04d}", data_type="simulated",
        segment=random.choice(SEGMENTS), use_case=random.choice(USE_CASES),
        annual_contract_value_inr=acv,
        **{f"{s.lower().replace(' ', '_').replace('-', '_')}_days": days[s] for s in STAGES},
        time_to_value_days=ttv, primary_delay_reason=reason,
        adoption_30d_pct=round(adoption_30d, 1),
        go_live_within_45d=int(ttv <= 45),
    ))

def write_csv(name, data, fields):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(data)

write_csv("simulated_deployments.csv", rows, list(rows[0].keys()))

# Stage bottleneck summary
total_ttv = sum(r["time_to_value_days"] for r in rows)
stage_rows = []
for stage in STAGES:
    key = f"{stage.lower().replace(' ', '_').replace('-', '_')}_days"
    vals = [r[key] for r in rows]
    stage_rows.append(dict(
        data_type="simulated", stage=stage,
        median_days=statistics.median(vals),
        p90_days=sorted(vals)[int(0.9 * len(vals)) - 1],
        share_of_total_cycle_pct=round(100 * sum(vals) / total_ttv, 1),
    ))
stage_rows.sort(key=lambda r: -r["share_of_total_cycle_pct"])
write_csv("stage_bottleneck_summary.csv", stage_rows, list(stage_rows[0].keys()))

# Delay reason impact
delay_rows = []
for reason in DELAY_REASONS:
    sub = [r for r in rows if r["primary_delay_reason"] == reason]
    delay_rows.append(dict(
        data_type="simulated", primary_delay_reason=reason,
        simulated_deployments=len(sub),
        share_pct=round(100 * len(sub) / len(rows), 1),
        median_time_to_value_days=statistics.median([r["time_to_value_days"] for r in sub]),
        median_adoption_30d_pct=round(statistics.median([r["adoption_30d_pct"] for r in sub]), 1),
    ))
delay_rows.sort(key=lambda r: -r["median_time_to_value_days"])
write_csv("delay_reason_summary.csv", delay_rows, list(delay_rows[0].keys()))

# Playbook scenario (simulated): pre-kickoff data-access checklist cuts
# Data access days 40%; standard connectors cut Integration days 25%;
# named client approver + fixed UAT window cuts UAT days 20%.
scenario = []
for name, cuts in [("Baseline (simulated)", {}),
                   ("Data-access checklist only", {"data_access_days": 0.40}),
                   ("Standard connector library only", {"integration_days": 0.25}),
                   ("Full implementation playbook", {"data_access_days": 0.40,
                                                     "integration_days": 0.25,
                                                     "uat_days": 0.20})]:
    new_ttv, pulled_forward = [], 0.0
    for r in rows:
        saved = sum(r[k] * v for k, v in cuts.items())
        new_ttv.append(r["time_to_value_days"] - saved)
        # Revenue pulled forward: ACV recognised earlier pro-rata (simulated)
        pulled_forward += r["annual_contract_value_inr"] * saved / 365
    scenario.append(dict(
        data_type="simulated", scenario=name,
        median_time_to_value_days=round(statistics.median(new_ttv), 1),
        share_go_live_within_45d_pct=round(100 * sum(t <= 45 for t in new_ttv) / len(new_ttv), 1),
        revenue_pulled_forward_inr=round(pulled_forward, 0),
        avg_days_saved=round(statistics.mean(
            [r["time_to_value_days"] - t for r, t in zip(rows, new_ttv)]), 1),
    ))
write_csv("playbook_scenario.csv", scenario, list(scenario[0].keys()))

ttvs = [r["time_to_value_days"] for r in rows]
print("SIMULATED DATA - fixed seed", SEED)
print(f"Deployments: {len(rows)} simulated")
print(f"Median time-to-value: {statistics.median(ttvs)} days; "
      f"p90 {sorted(ttvs)[int(0.9*len(ttvs))-1]} days; "
      f"within 45d {100*sum(r['go_live_within_45d'] for r in rows)/len(rows):.1f}%")
print(f"Median 30-day adoption: {statistics.median([r['adoption_30d_pct'] for r in rows]):.1f}%")
print("Stage share of cycle:")
for r in stage_rows:
    print(f"  {r['stage']}: median {r['median_days']}d, p90 {r['p90_days']}d, share {r['share_of_total_cycle_pct']}%")
print("Delay reasons:")
for r in delay_rows:
    print(f"  {r['primary_delay_reason']}: n={r['simulated_deployments']} ({r['share_pct']}%), "
          f"median TTV {r['median_time_to_value_days']}d, adoption {r['median_adoption_30d_pct']}%")
print("Scenarios:")
for r in scenario:
    print(f"  {r['scenario']}: median TTV {r['median_time_to_value_days']}d, "
          f"within45 {r['share_go_live_within_45d_pct']}%, "
          f"avg saved {r['avg_days_saved']}d, pulled forward INR {r['revenue_pulled_forward_inr']:,.0f}")
# Adoption split fast vs slow
fast = [r["adoption_30d_pct"] for r in rows if r["time_to_value_days"] <= 45]
slow = [r["adoption_30d_pct"] for r in rows if r["time_to_value_days"] > 60]
print(f"Adoption median <=45d: {statistics.median(fast):.1f}% (n={len(fast)}); "
      f">60d: {statistics.median(slow):.1f}% (n={len(slow)})")
