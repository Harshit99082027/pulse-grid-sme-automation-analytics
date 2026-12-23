"""
SME Automation ROI and Payback Analyser (SIMULATED DATA)
Pulse Grid Founder's Office project. All client records are simulated
with a fixed seed for method demonstration. No real client data is used.
"""
import csv
import os
import statistics
from collections import defaultdict
import random

SEED = 20261223
random.seed(SEED)
OUT = os.path.dirname(os.path.abspath(__file__))

# Simulated use-case economics: monthly task volume range, manual minutes,
# automation coverage, loaded hourly cost (INR), implementation fee (INR),
# monthly platform fee (INR), error rate before/after.
USE_CASES = {
    "Invoice processing":        dict(vol=(150, 900),  mins=(5, 10),  cover=(0.72, 0.92), wage=(280, 420), impl=(25000, 60000), fee=(4999, 9999), err=(0.035, 0.008)),
    "Lead follow-up and CRM":    dict(vol=(200, 1500), mins=(3, 7),   cover=(0.65, 0.88), wage=(300, 500), impl=(20000, 50000), fee=(3999, 8999), err=(0.060, 0.015)),
    "Inventory reconciliation":  dict(vol=(100, 800),  mins=(6, 14),  cover=(0.70, 0.90), wage=(260, 400), impl=(30000, 70000), fee=(4999, 10999), err=(0.045, 0.010)),
    "Support ticket triage":     dict(vol=(250, 2000), mins=(2.5, 6), cover=(0.60, 0.85), wage=(280, 450), impl=(20000, 55000), fee=(3999, 9999), err=(0.050, 0.018)),
    "Payroll and HR operations": dict(vol=(40, 350),   mins=(8, 18),  cover=(0.68, 0.88), wage=(320, 520), impl=(25000, 55000), fee=(4499, 9499), err=(0.030, 0.006)),
    "Sales reporting":           dict(vol=(30, 200),   mins=(20, 45), cover=(0.75, 0.95), wage=(380, 650), impl=(15000, 45000), fee=(3499, 7999), err=(0.055, 0.012)),
}
SEGMENTS = ["Retail and trading", "Manufacturing", "Professional services",
            "Healthcare clinics", "Logistics", "Education institutes"]
ERROR_COST_INR = 180  # simulated average rework cost per error

rows = []
for i in range(1, 481):
    use_case = random.choice(list(USE_CASES))
    p = USE_CASES[use_case]
    vol = random.randint(*p["vol"])
    mins = random.uniform(*p["mins"])
    cover = random.uniform(*p["cover"])
    wage = random.uniform(*p["wage"])
    impl = random.uniform(*p["impl"])
    fee = random.uniform(*p["fee"])
    err_before = p["err"][0] * random.uniform(0.7, 1.3)
    err_after = p["err"][1] * random.uniform(0.7, 1.3)
    employees = random.choice([8, 12, 18, 25, 40, 60, 90, 140])

    manual_hours = vol * mins / 60
    hours_saved = manual_hours * cover
    labour_saving = hours_saved * wage
    error_saving = vol * max(err_before - err_after, 0) * ERROR_COST_INR
    gross_saving = labour_saving + error_saving
    net_monthly = gross_saving - fee
    payback_months = impl / net_monthly if net_monthly > 0 else float("inf")
    roi_12m = (12 * net_monthly - impl) / impl if impl else 0
    cost_per_workflow = (fee + impl / 12) / max(vol * cover, 1)

    rows.append(dict(
        record_id=f"SIM-{i:04d}", data_type="simulated",
        segment=random.choice(SEGMENTS), employees=employees,
        use_case=use_case, monthly_volume=vol,
        manual_minutes_per_task=round(mins, 2),
        automation_coverage_pct=round(cover * 100, 1),
        loaded_hourly_cost_inr=round(wage, 0),
        implementation_fee_inr=round(impl, 0),
        monthly_platform_fee_inr=round(fee, 0),
        hours_saved_per_month=round(hours_saved, 1),
        gross_monthly_saving_inr=round(gross_saving, 0),
        net_monthly_saving_inr=round(net_monthly, 0),
        payback_months=round(payback_months, 2) if payback_months != float("inf") else "",
        roi_12m_pct=round(roi_12m * 100, 1),
        cost_per_automated_workflow_inr=round(cost_per_workflow, 2),
        payback_under_6m=int(payback_months < 6),
    ))

def write_csv(name, data, fields):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(data)

write_csv("simulated_client_use_cases.csv", rows, list(rows[0].keys()))

# Aggregate by use case (medians, robust to volume outliers)
summary = []
for uc in USE_CASES:
    sub = [r for r in rows if r["use_case"] == uc]
    med = lambda k: statistics.median([r[k] for r in sub if isinstance(r[k], (int, float))])
    summary.append(dict(
        data_type="simulated", use_case=uc, simulated_clients=len(sub),
        median_hours_saved_per_month=round(med("hours_saved_per_month"), 1),
        median_net_monthly_saving_inr=round(med("net_monthly_saving_inr"), 0),
        median_payback_months=round(med("payback_months"), 2),
        median_roi_12m_pct=round(med("roi_12m_pct"), 1),
        median_cost_per_automated_workflow_inr=round(med("cost_per_automated_workflow_inr"), 2),
        share_payback_under_6m_pct=round(100 * sum(r["payback_under_6m"] for r in sub) / len(sub), 1),
    ))
summary.sort(key=lambda r: r["median_payback_months"])
for rank, r in enumerate(summary, 1):
    r["priority_rank"] = rank
write_csv("use_case_roi_summary.csv", summary,
          ["priority_rank"] + [k for k in summary[0] if k != "priority_rank"])

# Sensitivity: coverage and wage shocks on median payback
sens = []
for cover_shock in (-0.15, -0.10, 0.0, 0.10):
    for wage_shock in (-0.20, 0.0, 0.20):
        paybacks = []
        for r in rows:
            p = USE_CASES[r["use_case"]]
            cover = min(max(r["automation_coverage_pct"] / 100 + cover_shock, 0.05), 0.98)
            hours = r["monthly_volume"] * r["manual_minutes_per_task"] / 60 * cover
            gross = hours * r["loaded_hourly_cost_inr"] * (1 + wage_shock) \
                + r["monthly_volume"] * (p["err"][0] - p["err"][1]) * ERROR_COST_INR
            net = gross - r["monthly_platform_fee_inr"]
            if net > 0:
                paybacks.append(r["implementation_fee_inr"] / net)
        sens.append(dict(data_type="simulated",
                         coverage_shock_pp=int(cover_shock * 100),
                         wage_shock_pct=int(wage_shock * 100),
                         median_payback_months=round(statistics.median(paybacks), 2),
                         share_payback_under_6m_pct=round(100 * sum(x < 6 for x in paybacks) / len(rows), 1)))
write_csv("payback_sensitivity.csv", sens, list(sens[0].keys()))

all_pay = [r["payback_months"] for r in rows if r["payback_months"] != ""]
print("SIMULATED DATA - fixed seed", SEED)
print(f"Records: {len(rows)} simulated SME use-case deployments")
print(f"Median hours saved/month: {statistics.median([r['hours_saved_per_month'] for r in rows]):.1f}")
print(f"Median net monthly saving (INR): {statistics.median([r['net_monthly_saving_inr'] for r in rows]):,.0f}")
print(f"Median payback (months): {statistics.median(all_pay):.2f}")
print(f"Share payback under 6 months: {100*sum(r['payback_under_6m'] for r in rows)/len(rows):.1f}%")
print(f"Median 12-month ROI: {statistics.median([r['roi_12m_pct'] for r in rows]):.1f}%")
print("Ranking by median payback:")
for r in summary:
    print(f"  {r['priority_rank']}. {r['use_case']}: payback {r['median_payback_months']}m, "
          f"net saving INR {r['median_net_monthly_saving_inr']:,.0f}/m, "
          f"hours {r['median_hours_saved_per_month']}/m, "
          f"under-6m {r['share_payback_under_6m_pct']}%, "
          f"cost/workflow INR {r['median_cost_per_automated_workflow_inr']}")
