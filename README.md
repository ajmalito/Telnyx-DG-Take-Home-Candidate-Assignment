# Relay Cloud Demand Gen: Take-Home

| Part | Where |
|---|---|
| 1. Diagnosis (1 page) | [`diagnosis.md`](diagnosis.md) |
| 2. Plan + 3-month budget | [`plan.md`](plan.md) |
| 3. Automation: **Search Term Guard** | `run.py`, `src/search_term_guard.py`, `config.yaml` |
| Output on your dataset | [`output/dashboard.html`](output/dashboard.html), [`output/summary.md`](output/summary.md), [`output/proposed_changes.csv`](output/proposed_changes.csv), [`output/auto_apply_negatives.csv`](output/auto_apply_negatives.csv) |
| Where AI helped / where I overrode it | [`AI_NOTES.md`](AI_NOTES.md) |

---

## Search Term Guard in 30 seconds

Every week it reads the Google Ads search term report and finds terms that **spend money but produce zero CRM leads**: job seekers, people wanting free tools, competitors' customers looking for their login page. It then hands you two lists:

| List | What's in it | What you do |
|---|---|---|
| ✅ **Auto-apply** | Clear junk with 0 CRM leads. Never brand terms, and never more than 40% of a campaign's spend. | Upload `auto_apply_negatives.csv` to Google Ads Editor. |
| 🙋 **Needs approval** | On-topic terms with 0 leads, expensive terms that still bring leads, winners to lock in as exact match, and anything over the cap | Review `proposed_changes.csv`. Every row says why. |

It also warns you when Google's conversion count stops matching the CRM. That's how it catches the Jul 2 "Pricing Page View" change, which made junk terms look like they convert. **It judges everything on CRM leads, never on platform conversions.**

**No API keys. No accounts. Runs in seconds.**

---

## Option 1: Run it yourself (3 commands)

You need **Python 3.9 or newer** (check with `python3 --version`).

```bash
git clone https://github.com/ajmalito/Telnyx-DG-Take-Home-Candidate-Assignment.git
cd Telnyx-DG-Take-Home-Candidate-Assignment
python3 -m pip install -r requirements.txt
python3 run.py
```

You'll see something like:

```
Read 28 search terms from Relay Cloud Paid Media Dataset (1).xlsx
6 auto-apply, 14 need approval, 4 conversion-signal warnings
Wrote summary.md, dashboard.html, proposed_changes.csv, auto_apply_negatives.csv to .../output
```

**Then open `output/dashboard.html` in your browser** (charts plus every proposed change), or read `output/summary.md` for the plain-language report.

**Using your own copy of the dataset:** drop the `.xlsx` into the `data/` folder (the newest file there is used automatically), or point at it directly:

```bash
python3 run.py --data "/path/to/Relay Cloud Paid Media Dataset.xlsx"
```

| File in `output/` | What it is |
|---|---|
| `dashboard.html` | **Start here.** Open in any browser, works offline. Wasted spend by term, the conversion-signal problem, and every change with its reason. |
| `summary.md` | Plain-language version of the same report. Wasted spend, what's safe to auto-apply, what needs you, and warnings. |
| `proposed_changes.csv` | Every proposed change with tier, numbers and reasoning. Opens in Excel or Google Sheets. |
| `auto_apply_negatives.csv` | Upload-ready negative keywords (Google Ads Editor format). |

<details>
<summary>Troubleshooting</summary>

- **`pip: command not found` or permission errors:** try `python3 -m pip install --user -r requirements.txt`, or use a virtual env: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`.
- **"Tab ... not found" or "missing columns":** the export changed. The message names the tab or column; update the matching name under `sheets:` or `columns:` in `config.yaml`.
- **"No .xlsx found in data/":** put the dataset in `data/` or use `--data`.
</details>

---

## Option 2: Use it in Claude Code

The repo includes a ready-made slash command: [`.claude/commands/search-term-guard.md`](.claude/commands/search-term-guard.md).

1. Install Claude Code if you don't have it (see [docs.claude.com](https://docs.claude.com/en/docs/claude-code/overview)).
2. Clone the repo and start Claude Code inside it:
   ```bash
   git clone https://github.com/ajmalito/Telnyx-DG-Take-Home-Candidate-Assignment.git
   cd Telnyx-DG-Take-Home-Candidate-Assignment
   claude
   ```
3. Type:
   ```
   /search-term-guard
   ```
   or, with your own dataset:
   ```
   /search-term-guard "/path/to/your dataset.xlsx"
   ```

Claude installs the requirements if needed and runs the tool. It then explains the results: the headline saving, the auto-apply list, and a recommendation for each needs-approval group. It never touches an ad account.

You can also just ask in plain English, e.g. *"Run run.py on the newest file in data/ and tell me which negatives to approve."*

---

## Option 3: Use it in the Claude desktop app (no terminal)

**If your desktop app has the Code tab:** open it, choose the cloned repo folder, and type `/search-term-guard`. It works exactly like Option 2.

**Otherwise, in a normal chat:**

1. On this GitHub page click **Code → Download ZIP**.
2. In Claude, make sure **code execution and file creation** is turned on in Settings (it lets Claude run Python).
3. Start a new chat and attach the **ZIP**, plus your dataset `.xlsx` if it's a newer one.
4. Paste this prompt:

   > Unzip the attached repo. If I attached a separate .xlsx, put it in the repo's `data/` folder. Install `requirements.txt`, then run `python3 run.py` from the repo root. Show me the plain-language summary from `output/summary.md`. List the auto-apply changes, and for each needs-approval change tell me whether to approve it and why. Then give me `output/proposed_changes.csv` and `output/auto_apply_negatives.csv` to download.

Claude runs the tool and gives you the report and the CSV files to download.

---

## Next month's data

- **Nothing is hard-coded.** Thresholds, junk-intent patterns, protected brand terms, tab names and column names all live in [`config.yaml`](config.yaml), with comments.
- A new junk term (e.g. "voice ai engineer salary") gets caught automatically. A good term that stops producing leads goes to *Needs approval*, never auto-blocked. Both were tested on a modified copy of the dataset.
- To add a junk pattern, add a `pattern` + `reason` pair under `junk_intent` in `config.yaml`.

## Running it every week

```cron
# Mondays 8am: drop the new export into data/, then:
0 8 * * 1 cd /path/to/repo && python3 run.py >> output/run.log 2>&1
```

On the job I'd post the summary to Slack or email. A human approves the *Needs approval* rows, and the auto tier is uploaded with Google Ads Editor (or the Google Ads API, once trusted).
