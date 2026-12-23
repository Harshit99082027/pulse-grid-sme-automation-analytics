# SME Segment Market Sizing and Pricing Sensitivity Model

**Simulated data throughout.** Firm counts, digital readiness, pain intensity, willingness to pay, and conversion rates are simulated assumptions, fixed seed 20261225. No real registry or company data.

## Question
Where is the obtainable market for AI automation sold to SMEs, which segments and city tiers deserve focus first, and what monthly price maximises revenue in each segment? This is the market-sizing and pricing work a Founder's Office intern would run before a segment or pricing decision.

## Data (simulated)
A simulated universe of 567,557 SMEs across six segments (retail and trading, manufacturing, professional services, healthcare clinics, logistics, education institutes) and three city tiers (Tier 1 metros, Tier 2 cities, Tier 3 and smaller). Each segment carries simulated digital readiness (share with cloud tools and a named operations owner), pain intensity on a 1 to 5 scale, and a willingness-to-pay anchor in rupees per month. Tier adjusts readiness up in Tier 1 and down in Tier 3.

## Method
- TAM = all simulated firms x ₹4,999 per month x 12. SAM = digitally ready firms only, same price.
- SOM (3-year obtainable) = SAM firms x a penetration rate driven by pain intensity and readiness, valued at the same reference price.
- Segments ranked by SOM ARR to set focus order; SAM split by city tier to set geographic order.
- Pricing sensitivity: trial-to-paid conversion decays exponentially as price moves above each segment's willingness-to-pay anchor, slower for high-pain segments. Six price points from ₹1,499 to ₹8,999 per month, reachable trials assumed at 2% of SAM per year, revenue compared per segment and blended.

## Finding (simulated)
TAM is ₹3,404.7 crore per year and SAM is ₹1,644.5 crore (48.3% of TAM) at the reference price. Three-year SOM is 2,688 firms and ₹16.16 crore ARR. Retail and trading (₹4.72 crore SOM ARR) and professional services (₹4.34 crore) together are 56.1% of obtainable ARR, and Tier 1 metros hold 53.4% of SAM. On pricing, a uniform ₹3,999 per month maximises blended simulated ARR at ₹3.64 crore per year, essentially tied with ₹4,999 at ₹3.63 crore and well ahead of ₹1,499 at ₹2.44 crore, so deep discounting destroys revenue in the model. Segment optima differ: ₹5,999 for manufacturing and logistics, ₹3,999 for retail, professional services, and healthcare, and ₹2,499 for education institutes.

## Action
Focus go-to-market on retail and trading plus professional services in Tier 1 metros first, price the core plan at ₹3,999 to ₹4,999 per month, hold a premium ₹5,999 tier for high-pain manufacturing and logistics workflows, and use a ₹2,499 entry tier only where willingness to pay is structurally low, such as education. Validate willingness to pay with pricing interviews before changing list price.

## Impact (simulated)
Segment-tiered pricing lifts simulated annual ARR from ₹3.64 crore at the best uniform price to ₹3.77 crore, a 3.6% gain, while concentrating on the top two segments targets 56.1% of the ₹16.16 crore three-year obtainable ARR with a narrower sales motion.

## Limitations
The firm universe, readiness, pain, and willingness-to-pay inputs are invented for method demonstration, so absolute crore figures are illustrative, not market facts. Penetration and conversion functions are assumed shapes. Competitor pricing, churn by price point, and cost to serve are excluded, so the revenue-maximising price may not be the profit-maximising price.

## Real fields that would replace assumptions
Registered SME counts by segment and city from Udyam or MCA data, digital-tool adoption from surveys or partner data, CRM win and loss rates by segment and quoted price, trial-to-paid conversion by price cohort, churn and support cost by plan, and competitor price points.

## Files
- `market_sizing_pricing_model.py` - simulation and modelling script (fixed seed).
- `tam_sam_som_by_segment_tier.csv` - TAM, SAM, and SOM for 18 segment and tier cells.
- `segment_focus_ranking.csv` - segments ranked by obtainable ARR.
- `pricing_sensitivity.csv` - conversion, customers, and ARR at six price points per segment.
- `findings.md` - headline findings.
