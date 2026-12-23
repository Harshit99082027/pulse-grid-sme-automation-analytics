# SME Automation ROI and Payback Analyser

**Simulated data throughout.** 480 simulated SME use-case deployments, fixed seed 20261223. No real client data.

## Question
For an AI automation provider selling to SMEs, which use cases create client value fastest, and which should be sold first? A Founder's Office answer needs client ROI in the client's own terms: hours saved, net monthly saving after fees, payback period, and cost per automated workflow.

## Data (simulated)
Each record is one simulated client deploying one of six use cases: sales reporting, lead follow-up and CRM, support ticket triage, inventory reconciliation, invoice processing, payroll and HR operations. Simulated inputs per record: monthly task volume, manual minutes per task, automation coverage, loaded hourly staff cost, implementation fee, monthly platform fee, and error rates before and after automation. Ranges differ by use case (for example, sales reporting is low volume but 20 to 45 minutes per task; support triage is high volume but 2.5 to 6 minutes).

## Method
- Hours saved per month = volume x manual minutes / 60 x automation coverage.
- Gross saving = hours saved x loaded hourly cost + errors avoided x a simulated ₹180 rework cost per error.
- Net monthly saving = gross saving minus monthly platform fee.
- Payback months = implementation fee / net monthly saving.
- Cost per automated workflow = (monthly fee + implementation fee amortised over 12 months) / automated tasks.
- Use cases ranked by median payback (medians, not means, so high-volume outliers do not drive the ranking).
- Sensitivity grid: automation coverage shocked by -15 to +10 percentage points and staff cost by -20% to +20%.

## Finding (simulated)
Median payback across all 480 simulated deployments is 2.39 months, with a median net saving of ₹14,549 per month (about ₹1.75 lakh annualised) and 46.3 hours saved per month; 72.3% pay back within 6 months. Sales reporting (1.45 months), lead follow-up and CRM (1.81 months), and support ticket triage (1.89 months) are the fastest. Payroll and HR operations is slowest at 3.89 months despite real savings, because volumes are low. Support triage has the lowest cost per automated workflow at ₹12.11, while sales reporting is ₹79.35 because each task is rare but expensive.

## Action
Lead the SME sales motion with the three sub-2-month use cases, sell sales reporting on value per report rather than cost per workflow, and bundle payroll and HR operations as an add-on once a faster use case has already paid back. Quote payback in proposals using the client's own volume and staff cost, and stress-test every quote at 15 points lower coverage.

## Impact (simulated)
Prioritising the top three use cases targets a median payback under 2 months and a median net client saving of roughly ₹17,400 to ₹22,100 per month. Even in the downside sensitivity case (coverage 15 points lower, staff cost 20% lower), median payback is 3.59 months and 55.6% of simulated deployments still pay back within 6 months, so the ROI story survives conservative assumptions.

## Limitations
Savings assume saved hours convert to cash or useful redeployment, which overstates value if staff time is slack. Error rework cost is a single simulated constant. Churn, implementation failure, and ramp-up time are not modelled, so payback is a steady-state figure. All input ranges are assumptions, not observed client economics.

## Real fields that would replace assumptions
Client-level task volume from product logs, time-and-motion or client-reported minutes per task, actual automation coverage and exception rate, client staff cost bands, contracted implementation and subscription fees, error and rework counts from support tickets, go-live date, and renewal or churn status to validate realised payback.

## Files
- `roi_payback_analyser.py` - simulation and analysis script (fixed seed).
- `simulated_client_use_cases.csv` - 480 simulated deployment records with computed ROI fields.
- `use_case_roi_summary.csv` - median ROI metrics and priority rank by use case.
- `payback_sensitivity.csv` - coverage and wage sensitivity grid.
- `findings.md` - headline findings.
