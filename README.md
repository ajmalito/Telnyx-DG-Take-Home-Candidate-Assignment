# Relay Cloud Demand Gen: Take-Home

| Part | Where |
|---|---|
| 1. Diagnosis (1 page) | [`diagnosis.md`](diagnosis.md) |
| 2. Plan + 3-month budget | [`plan.md`](plan.md) |
| 3. Automation: **Search Term Guard** | `run.py`, `src/search_term_guard.py`, `config.yaml` |
| Output on your dataset | [`output/summary.md`](output/summary.md), [`output/proposed_changes.csv`](output/proposed_changes.csv), [`output/auto_apply_negatives.csv`](output/auto_apply_negatives.csv) |
| Where AI helped / where I overrode it | [`AI_NOTES.md`](AI_NOTES.md) |

## Part 3: Search Term Guard

Every week it reads the Google search term report and finds terms that spend money with **zero CRM leads**. It proposes negatives with a plain-language reason for each, and splits the changes into:

- **Auto-apply**: clear junk intent (jobs, "free", competitor login/support, consumer TTS) with 0 CRM leads. Never touches protected brand terms, and stays under a per-campaign spend cap. Output is a Google Ads Editor bulk-upload CSV.
- **Needs approval**: on-topic terms with 0 leads, expensive terms that still produce leads, exact-match promotions for winners, batches over the cap, and conversion-signal problems.

It also checks whether **platform conversions per CRM lead jumped** in the latest month. This is how it catches the Jul 2 "Pricing Page View" change, which made junk terms look like they convert.

The key design choice: **it judges on CRM leads, never on platform conversions.**

### Run it (about 2 minutes)

```bash
git clone <this repo> && cd <repo>
python3 -m pip install pandas openpyxl pyyaml     # Python 3.9+
python3 run.py
```

- **Dataset:** put the `.xlsx` in `data/`. The script uses the newest file there. Or pass `--data "path/to/Relay Cloud Paid Media Dataset.xlsx"`. A copy of the provided dataset is already in `data/`.
- **API keys:** none. It is rules-based, so no LLM key is needed.
- **Output:** `output/summary.md` (read this first), `output/proposed_changes.csv` (every change, with tier and reasoning), `output/auto_apply_negatives.csv` (upload-ready).
- Options: `--output DIR`, `--config FILE`.

### Next month's data

- Thresholds, junk-intent patterns, protected terms, tab names and column names all live in `config.yaml`. No code changes are needed when numbers or labels change.
- No term is hard-coded. A new "voice ai engineer salary" term gets caught, and a good term that stops producing leads goes to approval instead of being auto-blocked (both tested on a modified copy of the dataset).
- If a tab or column is missing, it stops with a message saying which one, and which config key to update.

### Running it weekly

```cron
# Mondays 8am: drop the new export into data/, then:
0 8 * * 1 cd /path/to/repo && python3 run.py >> output/run.log 2>&1
```

On the job I would have the summary posted to Slack or email. A human approves the "Needs approval" rows, and the auto tier is uploaded with Google Ads Editor (or the Google Ads API, once trusted).
