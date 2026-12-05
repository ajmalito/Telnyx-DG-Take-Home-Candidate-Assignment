# Search Term Guard: weekly report (2026-12-04)

Dataset: `Relay Cloud Paid Media Dataset (1).xlsx`

## In plain language

Google is spending about **$6,547/month** on 13 search terms that produced **zero CRM leads** in the last 90 days (job seekers, people wanting free tools, competitors' customers looking for their login page).
- **6 changes are safe to apply automatically** (clear junk intent, blocking them is easy to undo). They save about **$2,800/month**. File: `auto_apply_negatives.csv`.
- **14 changes need your approval** because they touch on-topic terms, terms that do produce leads, or a large share of one campaign. File: `proposed_changes.csv`.

## Warning: Google's conversion signal is inflated

In the latest month these campaigns report far more platform conversions per CRM lead than before. Smart Bidding is optimising toward that inflated number, which is why junk terms look like they convert. **Needs approval:** set 'Pricing Page View' (or whatever action was added) to Secondary so bidding optimises on real leads.

| Campaign | Earlier months (platform conv per CRM lead) | Latest month |
|---|---|---|
| GS - Brand | 1.09 | 2.67 |
| GS - Competitor - Voice AI | 0.88 | 2.5 |
| GS - NonBrand - AI Contact Center | 1.05 | 2.35 |
| GS - NonBrand - Voice AI Agents | 1.05 | 2.61 |

## All proposed changes

| Tier | Action | Term | Campaign | 90d cost | CRM leads | Why |
|---|---|---|---|---|---|---|
| Auto-apply | Add exact-match negative | ai voice generator free | GS - NonBrand - Voice AI Agents | $2,340 | 0 | Looking for a free consumer tool. $2,340 spent, 0 CRM leads. Platform shows 11 conversion(s), but none became a CRM lead. |
| Auto-apply | Add exact-match negative | free ai voice changer | GS - NonBrand - Voice AI Agents | $1,890 | 0 | Looking for a free consumer tool. $1,890 spent, 0 CRM leads. Platform shows 5 conversion(s), but none became a CRM lead. |
| Auto-apply | Add exact-match negative | voice ai jobs | GS - NonBrand - Voice AI Agents | $1,710 | 0 | Job seeker, not a buyer. $1,710 spent, 0 CRM leads. Platform shows 6 conversion(s), but none became a CRM lead. |
| Auto-apply | Add exact-match negative | text to speech online free | GS - NonBrand - Voice AI Agents | $1,260 | 0 | Looking for a free consumer tool. $1,260 spent, 0 CRM leads. Platform shows 3 conversion(s), but none became a CRM lead. |
| Auto-apply | Add exact-match negative | chatgpt free | INF - GS - Category Search | $660 | 0 | Looking for a free consumer tool. $660 spent, 0 CRM leads. |
| Auto-apply | Add exact-match negative | free llm api | INF - GS - Category Search | $540 | 0 | Looking for a free consumer tool. $540 spent, 0 CRM leads. Platform shows 1 conversion(s), but none became a CRM lead. |
| Needs approval | Add as exact-match keyword | voice ai api | GS - NonBrand - Voice AI Agents | $5,490 | 22 | CPL $250 at or below campaign median $259 on Phrase match. Lock it in as exact to protect the volume. |
| Needs approval | Add as exact-match keyword | ai call center software | GS - NonBrand - AI Contact Center | $4,160 | 17 | CPL $245 at or below campaign median $252 on Phrase match. Lock it in as exact to protect the volume. |
| Needs approval | Add exact-match negative | ai receptionist free | GS - NonBrand - AI Contact Center | $2,640 | 0 | Looking for a free consumer tool. $2,640 spent, 0 CRM leads. Platform shows 14 conversion(s), but none became a CRM lead. Moved to approval: together these terms are 44% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Add exact-match negative | vapi login | GS - Competitor - Voice AI | $2,520 | 0 | Existing customer of a competitor looking for their own account or support. $2,520 spent, 0 CRM leads. Platform shows 2 conversion(s), but none became a CRM lead. Moved to approval: together these terms are 52% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Add exact-match negative | call center jobs remote | GS - NonBrand - AI Contact Center | $2,400 | 0 | Job seeker, not a buyer. $2,400 spent, 0 CRM leads. Platform shows 12 conversion(s), but none became a CRM lead. Moved to approval: together these terms are 44% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Add as exact-match keyword | build voice agent | GS - NonBrand - Voice AI Agents | $2,070 | 8 | CPL $259 at or below campaign median $259 on Broad match. Lock it in as exact to protect the volume. |
| Needs approval | Add exact-match negative | vapi status | GS - Competitor - Voice AI | $1,320 | 0 | Existing customer of a competitor looking for their own account or support. $1,320 spent, 0 CRM leads. Moved to approval: together these terms are 52% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Lower bid or tighten match type | open source llm api | INF - GS - Category Search | $1,260 | 3 | CPL $420 vs campaign median $111. It produces leads, so do not block it; review bid and landing page. |
| Needs approval | Add exact-match negative | chatgpt voice mode | GS - NonBrand - AI Contact Center | $960 | 0 | Searching for a consumer chatbot. $960 spent, 0 CRM leads. Platform shows 3 conversion(s), but none became a CRM lead. Moved to approval: together these terms are 44% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Add as exact-match keyword | retell ai vs | GS - Competitor - Voice AI | $960 | 3 | CPL $320 at or below campaign median $320 on Phrase match. Lock it in as exact to protect the volume. |
| Needs approval | Add exact-match negative | retell ai support | GS - Competitor - Voice AI | $840 | 0 | Existing customer of a competitor looking for their own account or support. $840 spent, 0 CRM leads. Moved to approval: together these terms are 52% of the campaign's total spend in the window, above the 40% auto-apply cap. |
| Needs approval | Add as exact-match keyword | llm inference api | INF - GS - Category Search | $780 | 7 | CPL $111 at or below campaign median $111 on Phrase match. Lock it in as exact to protect the volume. |
| Needs approval | Add as exact-match keyword | openai compatible api | INF - GS - Category Search | $570 | 6 | CPL $95 at or below campaign median $111 on Phrase match. Lock it in as exact to protect the volume. |
| Needs approval | Add exact-match negative | ai customer service jobs | GS - NonBrand - AI Contact Center | $560 | 0 | Job seeker, not a buyer. $560 spent, 0 CRM leads. Platform shows 1 conversion(s), but none became a CRM lead. Moved to approval: together these terms are 44% of the campaign's total spend in the window, above the 40% auto-apply cap. |

## What the bot does on its own vs. what needs a human

- **On its own:** exact-match negatives for zero-lead terms with clear junk intent, only while the batch stays under the per-campaign spend cap and never for protected (brand) terms.
- **Needs a human:** blocking on-topic terms, bid or match-type changes on terms that produce leads, conversion-action changes, and anything over the cap.
- **Undo rule:** if a campaign's CRM leads drop more than 15% over the 4 weeks after a batch is applied, review and remove that batch's negatives.
