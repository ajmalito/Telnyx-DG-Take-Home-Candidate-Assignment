"""Search Term Guard: finds Google Ads search terms that waste budget and proposes fixes.

Rules only, no API key needed. The key decision: judge terms on CRM leads,
never on platform conversions. Since Jul 2, "Pricing Page View" counts as a
primary Google conversion, so platform numbers say junk terms convert.
"""
import re

import pandas as pd

AUTO = "Auto-apply"
HUMAN = "Needs approval"


class SearchTermGuard:
    def __init__(self, config):
        self.cfg = config
        self.c = config["columns"]
        self.t = config["thresholds"]
        self.junk = [(re.compile(j["pattern"], re.I), j["reason"]) for j in config["junk_intent"]]
        self.protected = [p.lower() for p in config.get("protected_terms", [])]

    # ---------- loading ----------
    def load(self, path):
        xl = pd.ExcelFile(path)
        sheets = self.cfg["sheets"]
        if sheets["search_terms"] not in xl.sheet_names:
            raise ValueError(
                f"Tab '{sheets['search_terms']}' not found. Tabs in file: {xl.sheet_names}. "
                "Update sheets.search_terms in config.yaml."
            )
        st = xl.parse(sheets["search_terms"])
        missing = [v for v in self.c.values() if v not in st.columns]
        if missing:
            raise ValueError(f"Search terms tab is missing columns {missing}. Update columns in config.yaml.")
        st = st.dropna(subset=[self.c["term"]]).copy()
        for k in ("clicks", "cost", "platform_conv", "crm_leads"):
            st[self.c[k]] = pd.to_numeric(st[self.c[k]], errors="coerce").fillna(0)
        platform = xl.parse(sheets["platform"]) if sheets["platform"] in xl.sheet_names else None
        crm = xl.parse(sheets["crm"]) if sheets["crm"] in xl.sheet_names else None
        return st, platform, crm

    # ---------- detection ----------
    def _intent(self, term):
        for rx, reason in self.junk:
            if rx.search(term):
                return reason
        return None

    def campaign_spend(self, st, platform):
        """Real campaign spend over the report window (from Platform Performance), so the safety cap
        compares against what the campaign actually spent, not just the sampled search terms."""
        fallback = st.groupby(self.c["campaign"])[self.c["cost"]].sum()
        if platform is None or not {"Month", "Campaign", "Spend ($)"} <= set(platform.columns):
            return fallback
        p = platform.copy()
        p["_d"] = pd.to_datetime(p["Month"], format="%b %Y", errors="coerce")
        months = sorted(p["_d"].dropna().unique())[-max(1, round(self.cfg["window_days"] / 30)):]
        real = p[p["_d"].isin(months)].groupby("Campaign")["Spend ($)"].sum()
        return real.combine_first(fallback)

    def analyse(self, st, platform=None):
        c, t = self.c, self.t
        df = st.rename(columns={c["term"]: "term", c["campaign"]: "campaign", c["match_type"]: "match_type",
                                c["clicks"]: "clicks", c["cost"]: "cost",
                                c["platform_conv"]: "platform_conv", c["crm_leads"]: "crm_leads"})
        df["cpl"] = df["cost"] / df["crm_leads"].where(df["crm_leads"] > 0)
        camp_median_cpl = df[df["crm_leads"] > 0].groupby("campaign")["cpl"].median()
        camp_spend = self.campaign_spend(st, platform)
        monthly = 30 / self.cfg["window_days"]

        rows = []
        for _, r in df.iterrows():
            term = str(r["term"])
            intent = self._intent(term)
            protected = any(p in term.lower() for p in self.protected)
            median = camp_median_cpl.get(r["campaign"])
            base = dict(term=term, campaign=r["campaign"], match_type=r["match_type"], cost_90d=r["cost"],
                        platform_conv=int(r["platform_conv"]), crm_leads=int(r["crm_leads"]),
                        est_monthly_saving=round(r["cost"] * monthly))

            if r["crm_leads"] == 0 and r["cost"] >= t["min_spend_to_judge"]:
                fake = f" Platform shows {int(r['platform_conv'])} conversion(s), but none became a CRM lead." if r["platform_conv"] > 0 else ""
                if intent and not protected:
                    rows.append({**base, "action": "Add exact-match negative", "tier": AUTO,
                                 "reason": f"{intent}. ${r['cost']:,.0f} spent, 0 CRM leads.{fake}"})
                elif r["cost"] >= t["min_spend_no_intent_match"]:
                    rows.append({**base, "action": "Add exact-match negative", "tier": HUMAN,
                                 "reason": f"${r['cost']:,.0f} spent, 0 CRM leads, but the term looks on-topic. "
                                           f"A human should confirm before blocking it.{fake}"})
            elif r["crm_leads"] > 0 and median and r["cpl"] > t["expensive_cpl_multiple"] * median:
                rows.append({**base, "est_monthly_saving": 0, "action": "Lower bid or tighten match type",
                             "tier": HUMAN,
                             "reason": f"CPL ${r['cpl']:,.0f} vs campaign median ${median:,.0f}. "
                                       "It produces leads, so do not block it; review bid and landing page."})
            elif r["crm_leads"] > 0 and median and r["cpl"] <= median and r["match_type"] != "Exact":
                rows.append({**base, "est_monthly_saving": 0, "action": "Add as exact-match keyword",
                             "tier": HUMAN,
                             "reason": f"CPL ${r['cpl']:,.0f} at or below campaign median ${median:,.0f} "
                                       f"on {r['match_type']} match. Lock it in as exact to protect the volume."})

        out = pd.DataFrame(rows)
        if out.empty:
            return out
        # Safety cap: if auto negatives would remove too much of one campaign, a human decides.
        auto = out[out["tier"] == AUTO].groupby("campaign")["cost_90d"].sum()
        for camp, cost in auto.items():
            share = cost / camp_spend[camp]
            if share > self.t["max_auto_share_of_campaign_spend"]:
                mask = (out["campaign"] == camp) & (out["tier"] == AUTO)
                out.loc[mask, "tier"] = HUMAN
                out.loc[mask, "reason"] += (f" Moved to approval: together these terms are {share:.0%} of the "
                                            f"campaign's total spend in the window, above the "
                                            f"{self.t['max_auto_share_of_campaign_spend']:.0%} auto-apply cap.")
        order = {AUTO: 0, HUMAN: 1}
        return out.sort_values(["tier", "cost_90d"], key=lambda s: s.map(order) if s.name == "tier" else -s)

    def signal_check(self, platform, crm):
        """Platform conversions vs CRM leads per Google campaign, latest month vs the month before.
        If the ratio jumps, Smart Bidding is optimising to a non-lead action."""
        if platform is None or crm is None:
            return pd.DataFrame()
        try:
            p = platform[platform["Channel"] == "Google Search"][["Month", "Campaign", "Platform Conversions"]]
            l = crm[["Lead Created Month", "Campaign (last touch)", "Leads"]].rename(
                columns={"Lead Created Month": "Month", "Campaign (last touch)": "Campaign"})
        except KeyError:
            return pd.DataFrame()
        m = p.merge(l, on=["Month", "Campaign"])
        m["_d"] = pd.to_datetime(m["Month"], format="%b %Y", errors="coerce")
        m = m.sort_values("_d")
        m["ratio"] = m["Platform Conversions"] / m["Leads"].where(m["Leads"] > 0)
        latest = m["_d"].max()
        cur = m[m["_d"] == latest].set_index("Campaign")["ratio"]
        base = m[m["_d"] < latest].groupby("Campaign")["ratio"].min()
        res = pd.DataFrame({"baseline_ratio": base, "latest_ratio": cur}).dropna().round(2)
        jumped = res["latest_ratio"] > self.t["platform_to_crm_ratio_alert"] * res["baseline_ratio"]
        return res[jumped]
