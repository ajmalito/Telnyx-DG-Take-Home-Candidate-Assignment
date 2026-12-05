"""Weekly run: python run.py  (or python run.py --data path/to/file.xlsx)"""
import argparse
import glob
import os
import sys
from datetime import date

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from src.search_term_guard import AUTO, HUMAN, SearchTermGuard  # noqa: E402
from src import dashboard  # noqa: E402


def newest_dataset():
    files = glob.glob(os.path.join(HERE, "data", "*.xlsx"))
    if not files:
        sys.exit("No .xlsx found in data/. Put the dataset there or pass --data PATH.")
    return max(files, key=os.path.getmtime)


def write_summary(path, data_file, changes, signal, window_days):
    auto = changes[changes["tier"] == AUTO] if not changes.empty else changes
    human = changes[changes["tier"] == HUMAN] if not changes.empty else changes
    neg = changes[changes["action"].str.contains("negative")] if not changes.empty else changes
    waste_90d = neg["cost_90d"].sum() if not neg.empty else 0
    total_month = waste_90d * 30 / window_days
    L = [f"# Search Term Guard: weekly report ({date.today():%Y-%m-%d})", "",
         f"Dataset: `{os.path.basename(data_file)}`", "", "## In plain language", ""]
    if neg.empty:
        L.append("No search terms are wasting money this week. Nothing to do.")
    else:
        L.append(f"Google is spending about **${total_month:,.0f}/month** on {len(neg)} search terms that "
                 f"produced **zero CRM leads** in the last {window_days} days (job seekers, people wanting free "
                 f"tools, competitors' customers looking for their login page).")
        a = auto["est_monthly_saving"].sum() if not auto.empty else 0
        L.append(f"- **{len(auto)} changes are safe to apply automatically** (clear junk intent, blocking them "
                 f"is easy to undo). They save about **${a:,.0f}/month**. File: `auto_apply_negatives.csv`.")
        L.append(f"- **{len(human)} changes need your approval** because they touch on-topic terms, terms that "
                 f"do produce leads, or a large share of one campaign. File: `proposed_changes.csv`.")
    if not signal.empty:
        L += ["", "## Warning: Google's conversion signal is inflated", "",
              "In the latest month these campaigns report far more platform conversions per CRM lead than before. "
              "Smart Bidding is optimising toward that inflated number, which is why junk terms look like "
              "they convert. **Needs approval:** set 'Pricing Page View' (or whatever action was added) to "
              "Secondary so bidding optimises on real leads.", "",
              "| Campaign | Earlier months (platform conv per CRM lead) | Latest month |", "|---|---|---|"]
        L += [f"| {c} | {r.baseline_ratio} | {r.latest_ratio} |" for c, r in signal.iterrows()]
    if not changes.empty:
        L += ["", "## All proposed changes", "", "| Tier | Action | Term | Campaign | 90d cost | CRM leads | Why |",
              "|---|---|---|---|---|---|---|"]
        L += [f"| {r.tier} | {r.action} | {r.term} | {r.campaign} | ${r.cost_90d:,.0f} | {r.crm_leads} | {r.reason} |"
              for r in changes.itertuples()]
    L += ["", "## What the bot does on its own vs. what needs a human", "",
          "- **On its own:** exact-match negatives for zero-lead terms with clear junk intent, only while the batch "
          "stays under the per-campaign spend cap and never for protected (brand) terms.",
          "- **Needs a human:** blocking on-topic terms, bid or match-type changes on terms that produce leads, "
          "conversion-action changes, and anything over the cap.",
          "- **Undo rule:** if a campaign's CRM leads drop more than 15% over the 4 weeks after a batch is "
          "applied, review and remove that batch's negatives."]
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description="Search Term Guard: weekly wasted-spend check")
    ap.add_argument("--data", help="Path to the dataset .xlsx (default: newest file in data/)")
    ap.add_argument("--config", default=os.path.join(HERE, "config.yaml"))
    ap.add_argument("--output", default=os.path.join(HERE, "output"))
    args = ap.parse_args()

    data_file = args.data or newest_dataset()
    with open(args.config) as f:
        cfg = yaml.safe_load(f)
    guard = SearchTermGuard(cfg)
    st, platform, crm = guard.load(data_file)
    changes = guard.analyse(st, platform)
    signal = guard.signal_check(platform, crm)

    os.makedirs(args.output, exist_ok=True)
    cols = ["tier", "action", "term", "campaign", "match_type", "cost_90d", "platform_conv", "crm_leads",
            "est_monthly_saving", "reason"]
    if changes.empty:
        changes = changes.reindex(columns=cols)
    changes[cols].to_csv(os.path.join(args.output, "proposed_changes.csv"), index=False)
    # Google Ads Editor bulk-upload format for the auto tier
    auto = changes[changes["tier"] == AUTO]
    auto.assign(**{"Campaign": auto["campaign"], "Keyword": "[" + auto["term"] + "]",
                   "Criterion Type": "Negative exact"})[["Campaign", "Keyword", "Criterion Type"]] \
        .to_csv(os.path.join(args.output, "auto_apply_negatives.csv"), index=False)
    write_summary(os.path.join(args.output, "summary.md"), data_file, changes, signal, cfg["window_days"])
    dashboard.build(os.path.join(args.output, "dashboard.html"), os.path.basename(data_file), changes, signal,
                    platform, crm, cfg["window_days"])

    print(f"Read {len(st)} search terms from {os.path.basename(data_file)}")
    print(f"{(changes['tier'] == AUTO).sum()} auto-apply, {(changes['tier'] == HUMAN).sum()} need approval, "
          f"{len(signal)} conversion-signal warnings")
    print(f"Wrote summary.md, dashboard.html, proposed_changes.csv, auto_apply_negatives.csv to {args.output}")


if __name__ == "__main__":
    main()
