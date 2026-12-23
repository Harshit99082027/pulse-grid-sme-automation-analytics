# Deployment Pipeline and Time-to-Value Tracker

**Simulated data throughout.** 420 simulated client deployments, fixed seed 20261224. No real client data.

## Question
How long does an SME automation deployment take from discovery to go-live, where does the cycle lose time, and what operational fixes would pull revenue and client value forward? For a Founder's Office, time-to-value is both a client-experience metric and a revenue-recognition lever.

## Data (simulated)
Each record is one simulated deployment across seven stages: discovery, proposal, contracting, data access, integration, UAT, and go-live. Stage durations are lognormally distributed around simulated medians, and each deployment carries one primary delay reason (client data access pending, third-party API or tool limits, client approver unavailable, scope change mid-build, internal implementation queue, or no material delay) which inflates the stage it typically blocks. Records also carry segment, use case, annual contract value, and simulated 30-day adoption.

## Method
- Time-to-value (TTV) = sum of the seven stage durations, discovery start to go-live.
- Bottleneck analysis: median and p90 days per stage, and each stage's share of total cycle time.
- Delay analysis: frequency, median TTV, and median 30-day adoption by primary delay reason.
- Playbook scenario: a pre-kickoff data-access checklist cuts data-access days 40%, a standard connector library cuts integration days 25%, and a named client approver with a fixed UAT window cuts UAT days 20%. Revenue pulled forward = annual contract value x days saved / 365, summed across deployments.

## Finding (simulated)
Median TTV is 46 days (p90 63 days) and only 48.1% of simulated deployments go live within 45 days. Integration (27.1% of cycle time, median 11 days) and data access (22.0%, median 9 days) together are 49.1% of the cycle. Client data access pending is the most common delay reason at 31.7% of deployments, with median TTV of 49 days versus 41 days with no material delay. Deployments live within 45 days show 83.0% median 30-day adoption versus 75.5% for those taking over 60 days.

## Action
Run a three-part implementation playbook: data-access checklist and credential collection before kickoff, a standard connector library for common SME tools to cut integration build time, and a named client approver with a pre-booked UAT window in the contract. Track stage-level ageing weekly and escalate any deployment stuck in data access beyond 10 days.

## Impact (simulated)
The full playbook cuts median TTV from 46.0 to 38.2 days (8.8 days saved on average), lifts go-live within 45 days from 48.1% to 76.9%, and pulls forward ₹9.92 lakh of contract value across the 420 simulated deployments. The data-access checklist alone recovers 4.2 days on average and ₹4.71 lakh pulled forward, making it the highest-return first fix.

## Limitations
Stage durations and delay frequencies are assumed, and each deployment gets exactly one delay reason, while real deployments stack delays. Adoption is modelled as a function of TTV, so the adoption gap is an assumption to test, not evidence. Revenue pulled forward assumes recognition starts at go-live and ignores churn or delayed payment.

## Real fields that would replace assumptions
CRM stage timestamps (discovery, proposal sent, contract signed), data-access request and grant timestamps, integration start and end, UAT sign-off date, go-live date, delay reason codes from the implementation team, contract value and billing start date, and product usage in the first 30 days.

## Files
- `deployment_pipeline_tracker.py` - simulation and analysis script (fixed seed).
- `simulated_deployments.csv` - 420 simulated deployment records with stage durations.
- `stage_bottleneck_summary.csv` - median, p90, and cycle share by stage.
- `delay_reason_summary.csv` - frequency, TTV, and adoption by delay reason.
- `playbook_scenario.csv` - baseline versus playbook scenarios.
- `findings.md` - headline findings.
