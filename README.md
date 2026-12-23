# Pulse Grid: Founder's Office Analytics Projects

Three independent projects built for an AI automation for SMEs context, from a Founder's Office Intern (MBA) angle: client ROI, deployment operations, and market sizing with pricing.

**All data in this folder is simulated.** Every script uses a fixed random seed, every CSV carries a `data_type = simulated` column, and every number in the findings comes from running the scripts. No real client, company, or market data is used, and no simulated figure should be quoted as a real Pulse Grid result.

## Projects

1. `01-sme-automation-roi-payback-analyser/` - Which automation use cases pay back fastest for an SME client, and where should sales effort go first?
2. `02-deployment-pipeline-time-to-value-tracker/` - Where does the sales-to-go-live cycle lose time, and what would an implementation playbook recover?
3. `03-sme-segment-market-sizing-pricing-sensitivity/` - How large is the obtainable market by SME segment and city tier, and what price maximises revenue in each segment?

## How to run

Each project folder has one self-contained Python script (standard library only). Run it from anywhere; CSV outputs are written next to the script.

```bash
python3 01-sme-automation-roi-payback-analyser/roi_payback_analyser.py
python3 02-deployment-pipeline-time-to-value-tracker/deployment_pipeline_tracker.py
python3 03-sme-segment-market-sizing-pricing-sensitivity/market_sizing_pricing_model.py
```

Each project folder contains the script, the generated CSV outputs, a `findings.md` with the headline results, and a `README.md` covering the question, data, method, finding, action, impact, limitations, and the real fields that would replace each simulated assumption.
