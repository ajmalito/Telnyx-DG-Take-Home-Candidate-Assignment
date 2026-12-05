# Where AI helped, and where I overrode it

I used AI coding agents throughout. They wrote the first version of the engine, the documents, and the dataset analysis.

## Where the AI did well
- **Scaffolding and speed.** It set up the pandas loading, the config-driven thresholds and the CSV/Markdown outputs in minutes.
- **Spotting patterns across tabs.** It quickly linked the Change Log to the data: the Jul 2 "Pricing Page View" change lines up with the jump in platform conversions, and the Aug 10 frequency-cap removal lines up with the retargeting CTR decay.
- **Doing the arithmetic.** Cost per SQO by mature cohort, first-touch vs last-touch crosstabs, and cost per active key by source, all checked against the raw tabs.

## Where I overrode or corrected it
1. **It trusted platform conversions.** The first version ranked "winning" search terms by platform conversions per dollar. It recommended **"ai receptionist free", "call center jobs remote" and "ai voice generator free" as keywords to expand**. All three have 0 CRM leads; their "conversions" are mostly pricing page views. I rebuilt the logic to judge only on CRM leads.
2. **Its keyword matching was too blunt.** "receptionist" was on the junk list, so it flagged **"ai receptionist for business" (8 CRM leads, $210 CPL)**, one of the best terms in the account, as waste. I replaced the single word list with intent patterns that each carry a reason, and a term that produces leads can never be auto-negated.
3. **It had no line between "do it" and "ask me".** Everything was one list. I added the Auto-apply / Needs approval tiers, a per-campaign spend cap and protected brand terms. The cap is measured against real campaign spend, not just the sampled search terms.
4. **It read immature months as decline.** It flagged Aug–Sep as a "conversion gap" and an SQO drop. Lead-to-opportunity takes 3–12 weeks, so I judge Voice AI on Apr–Jun cohorts only.
5. **Its budget had no math.** The first plan had a 65/35 split with round numbers. I kept the split but rebuilt every line from mature cost per SQO and pipeline per $, plus cost per active key for Inference, and added ramp gates and kill rules.
6. **Repo hygiene.** It left two diverging copies of the engine, `__pycache__`, `.DS_Store`, a README pointing to a script that didn't exist, and a "Q1 2026" plan title. I cleaned all of these up.
