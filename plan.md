# Part 2: Plan (Oct to Dec 2026)

## Fix per issue

| # | Issue | What I change | How I measure it, and when | Reverse it if |
|---|---|---|---|---|
| 1 | Budget moved by CPA | Rebuild ABM to $12K/mo. Take Reddit Voice AI to $0 (developer audiences move to the Inference Reddit campaign, where they do convert). Every budget move is judged on **cost per SQO and pipeline per $, from cohorts at least 6 weeks old**. | ABM SQOs from Oct–Nov lead cohorts, read in mid-Dec and again in Jan. Target ≤ $3,000/SQO. | ABM cost per SQO > $4,500 on Oct–Nov cohorts, **or** sales says Voice AI developer signups were sourcing deals the CRM missed. |
| 2 | Search term waste | Add the negatives in `output/proposed_changes.csv`. Move Non-Brand to Phrase/Exact on the proven terms. Run the **Search Term Guard** (Part 3) weekly. | Google zero-lead spend share: weekly, target < 10% (from ~30%). CRM leads per Non-Brand campaign over 4 weeks: should hold. | A campaign's CRM leads drop > 15% over 4 weeks after a negatives batch. Then remove that batch. |
| 3 | Fake conversion signal | Set "Pricing Page View" to **Secondary**. Make CRM-qualified leads (offline conversion import) the primary conversion. Give Smart Bidding 2 weeks to re-learn. | Platform conversions per CRM lead back to ~1.0 within 2 weeks. CPL on CRM leads over 4–6 weeks. | CRM lead volume falls > 20% for 3+ weeks after re-learning. Then fall back to form fill only, never page view. |
| 4 | Last-touch blind spot | Report first touch and last touch side by side, from the Opportunities tab, in the monthly review. Budget decisions use both. | Monthly. Every channel's first-touch and last-touch pipeline goes in one table. | n/a (reporting change) |
| 5 | Retargeting fatigue | Cap frequency at 3 per week. Narrow the audience to ABM accounts plus pricing and docs visitors. Refresh creative every 4 weeks. Budget $4K. | CTR back above 0.20% within 2 weeks. Leads from retargeting per month. | CTR still < 0.12% after 4 weeks on fresh creative. Then cut to $2K. |
| 6 | Inference Display | Pause it ($3.5K/mo moves to Reddit and Category Search). | API keys and active keys from the reallocated budget, monthly. | Branded "relay inference" search drops > 20% within 6 weeks of the pause. Then re-test at $1.5K on developer-only sites. |

## 3-month budget: $55K/mo, **65% Voice AI pipeline / 35% Inference awareness**

| Goal | Campaign | Sep actual | Oct | Nov | Dec | Why |
|---|---|---:|---:|---:|---:|---|
| Voice AI | LI - ABM - Enterprise | $6.1K | **$12.0K** | $12.0K | $12.0K | $2,486/SQO. Source of 76% of won revenue (first touch). |
| Voice AI | GS - NonBrand - Voice AI | $9.4K | $8.5K | $8.5K | $8.5K | ~$2.4K/mo of junk removed; part of it reinvested in exact-match winners |
| Voice AI | GS - Brand | $3.1K | $3.0K | $3.0K | $3.0K | Keep. $405/SQO, capped by demand. |
| Voice AI | PG - Retargeting | $5.7K | $4.0K | $4.0K | $4.0K | Frequency cap, ABM + high-intent audiences only |
| Voice AI | GS - NonBrand - AI Contact Center | $4.9K | $3.5K | $3.5K | $3.5K | $4,952/SQO. Junk removed, smaller test. |
| Voice AI | LI - Lead Gen Form | $4.4K | $3.0K | $3.0K | $3.0K | $3,556/SQO, low pipeline per $ ($4.7) |
| Voice AI | GS - Competitor | $3.0K | $2.0K | $2.0K | $2.0K | 52% of spend was login/status/support |
| Voice AI | RD - Voice AI Dev Signups | $8.1K | **$0** | $0 | $0 | $17,107/SQO, 18% business email |
| **Voice AI total** | | $44.7K | **$36.0K** | $36.0K | $36.0K | |
| Inference | INF - RD - Developer Communities | $2.0K | **$6.0K** | $7.5K | $9.0K | $49/active key. Each step up only if the gate below holds. |
| Inference | INF - LI - Video Awareness | $3.9K | $4.0K | $4.0K | $4.0K | Only enterprise-facing Inference touch. Judged on awareness, not keys. |
| Inference | INF - GS - Category Search | $1.5K | $3.0K | $3.0K | $3.0K | $95–111 CPL on intent terms, after negatives |
| Inference | INF - PG - Display | $3.4K | $0 | $0 | $0 | 0 active keys |
| Inference | Inference test reserve | – | $6.0K | $4.5K | $3.0K | New developer channels (newsletters, YouTube dev creators). Unused reserve goes to Reddit if gated in, otherwise to ABM. |
| **Inference total** | | $10.9K | **$19.0K** | $19.0K | $19.0K | |
| **Total** | | $55.6K | **$55.0K** | $55.0K | $55.0K | |

**By channel per month:** Google $20.0K · LinkedIn $19.0K · Reddit $6.0K → $9.0K · Programmatic $4.0K · Test reserve $6.0K → $3.0K.

### The math behind the Voice AI number

Using the mature Apr–Jun cost per SQO and pipeline per $ for each campaign:

| Campaign | Monthly $ | Cost/SQO (Apr–Jun) | SQOs/mo | Pipeline per $ | Pipeline/mo |
|---|---:|---:|---:|---:|---:|
| LI ABM | 12,000 | 2,486 | 4.8 | 36.6 | $439K |
| GS Brand | 3,000 | 405 | 7.4 | 123.3 | $370K |
| GS NonBrand Voice AI | 8,500 | 2,223 | 3.8 | 20.3 | $173K |
| PG Retargeting | 4,000 | 2,979 | 1.3 | 50.0 | $200K |
| GS Competitor | 2,000 | 2,971 | 0.7 | 21.3 | $43K |
| GS AI Contact Center | 3,500 | 4,952 | 0.7 | 6.1 | $21K |
| LI Lead Gen Form | 3,000 | 3,556 | 0.8 | 4.7 | $14K |
| **Total** | **36,000** | **~1,850** | **~19.5** | | **~$1.26M** |

Apr–Jun Voice AI produced **20.7 SQOs and $1.23M pipeline a month on $44K**. This plan keeps the same SQO and pipeline volume on **$8K/mo less**, and that saving pays for most of the Inference budget. The estimate is conservative: it does not count the junk removed from Google, and Brand and Retargeting are partly fed by ABM, so restoring ABM should lift them too.

## How I judge the Inference spend (no SQOs yet)

Inference is self-serve, so the funnel is **API key → active key (>1M tokens/month) → first paid usage → usage revenue**. Every number is measured by first-touch source from the *Inference Usage by Source* tab.

| Metric | Now (Jul–Sep) | Target by Dec | Used for |
|---|---|---|---|
| **Cost per active key** (main KPI) | Reddit $49, Search $299, LinkedIn Video $3,980, Display ∞ | Paid blended ≤ $150. Reddit ≤ $75 at $9K/mo. | Budget moves between Inference channels |
| Activation rate (active ÷ keys created) | Reddit 42%, Search 44% | ≥ 35% | Lead quality check: are these real developers? |
| Usage revenue per $1 spent (in month) | Reddit ~$0.94 | ≥ $1.00 and rising as cohorts compound | Payback |
| Branded search "relay inference" | 6.8K impressions (Sep) | ≥ 12K/mo | Awareness (mainly LinkedIn Video) |
| Enterprise inference trials + sales conversations mentioning Inference | 8 trials, 33 conversations (Sep) | ≥ 15 trials/mo | Early sign of the future enterprise pipeline |

**Reddit ramp gate:** go to the next step ($6K → $7.5K → $9K) only if last month's Reddit cost per active key was ≤ $75 and activation was ≥ 35%. At $2K/mo Reddit produced ~95 keys a month. I don't know yet whether that scales, which is why it ramps in steps instead of jumping.

**Kill rule:** any Inference channel above $300 per active key for 2 months in a row loses its budget. LinkedIn Video is the exception: it is judged on branded search and enterprise trials, and gets cut if neither grows by end of Nov.

**Caveat:** organic is growing faster than paid (920 of 1,302 keys had no paid touch). Paid Inference should be judged on its own cost per active key, not on total Inference growth, or it will take credit for organic demand.
