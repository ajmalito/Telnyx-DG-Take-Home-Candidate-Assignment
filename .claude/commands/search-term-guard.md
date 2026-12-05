---
description: Run Search Term Guard on the paid media dataset and explain the results
argument-hint: "[optional path to .xlsx]"
---

Run the Search Term Guard weekly check in this repo and walk me through the results.

1. If `pandas`, `openpyxl` or `pyyaml` is missing, run `python3 -m pip install -r requirements.txt`.
2. Run `python3 run.py $ARGUMENTS` from the repo root. With no argument it uses the newest `.xlsx` in `data/`. If it fails because a tab or column is missing, tell me which one and which key in `config.yaml` to change. Don't edit the code.
3. Read `output/summary.md` and `output/proposed_changes.csv`, then give me:
   - The headline: monthly wasted spend and how much the auto-apply tier saves.
   - The auto-apply changes, as a short list.
   - The needs-approval changes, grouped by action, with a one-line recommendation for each group (approve / reject / look closer) and why.
   - Any conversion-signal warning, in plain language.
4. Don't upload or change anything in an ad account. Only point me to `output/auto_apply_negatives.csv` for upload.
