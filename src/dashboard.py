"""Builds output/dashboard.html: one self-contained page, no internet or CDN needed.

Charts are plain SVG generated here, so every bar carries its value label and the
page renders the same anywhere (email attachment, GitHub Pages, offline).
"""
import html
from datetime import date

import pandas as pd

AUTO, HUMAN = "Auto-apply", "Needs approval"

CSS = """
.viz-root{color-scheme:light;--surface-0:#f7f7f5;--surface-1:#ffffff;--text-primary:#191919;
--text-secondary:#666666;--grid:#e8e8e6;--border:#e3e3e0;--series-1:#257de0;--series-2:#f47230;
--muted:#b4b4b0;--chip-auto-bg:#e6f0fc;--chip-human-bg:#fdeee5}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;
--surface-0:#111111;--surface-1:#191919;--text-primary:#efefef;--text-secondary:#9c9c9c;--grid:#2c2c2c;
--border:#2f2f2f;--series-1:#338ced;--series-2:#e76624;--muted:#5c5c5c;--chip-auto-bg:#14273d;--chip-human-bg:#3a2216}}
*{box-sizing:border-box}
body{margin:0;background:var(--surface-0)}
.viz-root{font:14px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
color:var(--text-primary);background:var(--surface-0);padding:40px 24px 64px;min-height:100vh}
.wrap{max-width:1080px;margin:0 auto}
header{margin-bottom:28px}
.eyebrow{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--text-secondary);margin:0 0 6px}
h1{font-size:26px;line-height:1.2;margin:0 0 8px;font-weight:650;letter-spacing:-.01em}
.lede{color:var(--text-secondary);margin:0;max-width:760px}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 20px}
.tile{background:var(--surface-1);border:1px solid var(--border);border-radius:12px;padding:16px 18px}
.tile .label{font-size:12.5px;color:var(--text-secondary);margin:0 0 6px}
.tile .value{font-size:28px;font-weight:650;letter-spacing:-.02em;font-variant-numeric:tabular-nums;margin:0}
.tile .sub{font-size:12.5px;color:var(--text-secondary);margin:4px 0 0}
.card{background:var(--surface-1);border:1px solid var(--border);border-radius:12px;padding:22px 24px;margin:0 0 20px}
.card h2{font-size:16px;font-weight:620;margin:0 0 4px}
.card .note{font-size:13px;color:var(--text-secondary);margin:0 0 16px;max-width:820px}
.legend{display:flex;gap:18px;flex-wrap:wrap;font-size:12.5px;color:var(--text-secondary);margin:0 0 10px}
.legend span{display:inline-flex;align-items:center;gap:6px}
.sw{width:10px;height:10px;border-radius:3px;display:inline-block}
.dot{width:10px;height:10px;border-radius:50%;display:inline-block}
svg text{font-family:inherit}
svg .lbl{fill:var(--text-primary);font-size:12.5px}
svg .lbl2{fill:var(--text-secondary);font-size:11.5px}
svg .val{fill:var(--text-primary);font-size:12.5px;font-weight:600;font-variant-numeric:tabular-nums}
svg .axis{fill:var(--text-secondary);font-size:11px;font-variant-numeric:tabular-nums}
svg .grid{stroke:var(--grid);stroke-width:1}
svg .hit:hover+.bar,svg .bar:hover{opacity:.82}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;font-weight:600;color:var(--text-secondary);font-size:12px;padding:8px 10px;border-bottom:1px solid var(--border);white-space:nowrap}
td{padding:9px 10px;border-bottom:1px solid var(--border);vertical-align:top}
td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
th.num{text-align:right}
tr:last-child td{border-bottom:0}
.chip{display:inline-block;font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:999px;white-space:nowrap}
.chip.auto{background:var(--chip-auto-bg);color:var(--text-primary)}
.chip.human{background:var(--chip-human-bg);color:var(--text-primary)}
.chip::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;vertical-align:1px}
.chip.auto::before{background:var(--series-1)}.chip.human::before{background:var(--series-2)}
.why{color:var(--text-secondary);font-size:12.5px;max-width:420px}
footer{color:var(--text-secondary);font-size:12px;margin-top:8px}
@media (max-width:820px){.tiles{grid-template-columns:repeat(2,1fr)}}
"""


def _e(s):
    return html.escape(str(s))


def _money(v):
    return f"${v:,.0f}"


def _bar_path(x, y, w, h, r=4):
    """Bar anchored on the left baseline, rounded only at its data end (right)."""
    r = min(r, w / 2, h / 2) if w > 0 else 0
    return (f"M{x},{y}H{x + w - r}Q{x + w},{y} {x + w},{y + r}V{y + h - r}"
            f"Q{x + w},{y + h} {x + w - r},{y + h}H{x}Z")


def _nice_max(v, steps=4):
    import math
    if v <= 0:
        return 1
    raw = v / steps
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    return math.ceil(v / step) * step, step


def waste_chart(neg):
    """Ranked horizontal bars: 90-day cost of every zero-lead term, colored by tier, every bar labeled."""
    neg = neg.sort_values("cost_90d", ascending=False)
    label_w, value_w, plot_w, row, bar_h, top = 300, 70, 600, 30, 16, 26
    width = label_w + plot_w + value_w
    vmax, step = _nice_max(neg["cost_90d"].max() * 1.04, steps=5)
    height = top + row * len(neg) + 8
    sx = lambda v: plot_w * v / vmax
    out = [f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" '
           f'aria-label="90-day cost of search terms with zero CRM leads">']
    t = 0
    while t <= vmax + 1e-9:
        x = label_w + sx(t)
        out.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{top - 6}" y2="{height - 4}"/>')
        out.append(f'<text class="axis" x="{x:.1f}" y="{top - 12}" text-anchor="middle">{_money(t)}</text>')
        t += step
    for i, r in enumerate(neg.itertuples()):
        y = top + i * row + (row - bar_h) / 2
        color = "var(--series-1)" if r.tier == AUTO else "var(--series-2)"
        w = max(sx(r.cost_90d), 2)
        tip = (f"{r.term} | {r.campaign} | {_money(r.cost_90d)} in 90 days | {r.platform_conv} platform conversions, "
               f"0 CRM leads | {r.tier}")
        out.append(f'<g><title>{_e(tip)}</title>'
                   f'<rect class="hit" x="0" y="{top + i * row}" width="{width}" height="{row}" fill="transparent"/>'
                   f'<path class="bar" d="{_bar_path(label_w, y, w, bar_h)}" fill="{color}"/>'
                   f'<text class="lbl" x="{label_w - 12}" y="{y + bar_h / 2 - 1}" text-anchor="end" dominant-baseline="middle">{_e(r.term)}</text>'
                   f'<text class="val" x="{label_w + w + 8}" y="{y + bar_h / 2}" dominant-baseline="middle">{_money(r.cost_90d)}</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def signal_chart(sig):
    """Dumbbell: platform conversions per CRM lead, before vs. after the Jul 2 change, per Google campaign."""
    label_w, value_pad, plot_w, row, top = 300, 60, 560, 40, 26
    width = label_w + plot_w + value_pad
    vmax, step = _nice_max(max(sig["after"].max(), 1.0) * 1.08)
    height = top + row * len(sig) + 8
    sx = lambda v: label_w + plot_w * v / vmax
    out = [f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" '
           f'aria-label="Platform conversions per CRM lead, before and after July">']
    t = 0
    while t <= vmax + 1e-9:
        x = sx(t)
        out.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{top - 6}" y2="{height - 4}"/>')
        out.append(f'<text class="axis" x="{x:.1f}" y="{top - 12}" text-anchor="middle">{t:g}×</text>')
        t += step
    for i, (camp, r) in enumerate(sig.iterrows()):
        cy = top + i * row + row / 2
        x0, x1 = sx(r["before"]), sx(r["after"])
        tip = f"{camp} | Apr–Jun: {r['before']:.2f} platform conversions per CRM lead | Jul–Sep: {r['after']:.2f}"
        out.append(f'<g><title>{_e(tip)}</title>'
                   f'<rect class="hit" x="0" y="{top + i * row}" width="{width}" height="{row}" fill="transparent"/>'
                   f'<text class="lbl" x="{label_w - 12}" y="{cy}" text-anchor="end" dominant-baseline="middle">{_e(camp)}</text>'
                   f'<line x1="{x0:.1f}" x2="{x1:.1f}" y1="{cy}" y2="{cy}" stroke="var(--muted)" stroke-width="2"/>'
                   f'<circle cx="{x0:.1f}" cy="{cy}" r="6" fill="var(--muted)" stroke="var(--surface-1)" stroke-width="2"/>'
                   f'<circle cx="{x1:.1f}" cy="{cy}" r="6" fill="var(--series-2)" stroke="var(--surface-1)" stroke-width="2"/>'
                   f'<text class="axis" x="{x0 - 11:.1f}" y="{cy}" text-anchor="end" dominant-baseline="middle">{r["before"]:.2f}×</text>'
                   f'<text class="val" x="{x1 + 11:.1f}" y="{cy}" dominant-baseline="middle">{r["after"]:.2f}×</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def signal_before_after(platform, crm, change_month="Jul 2026"):
    """Platform conversions per CRM lead per Google campaign, before vs. from the change month on."""
    try:
        p = platform[platform["Channel"] == "Google Search"][["Month", "Campaign", "Platform Conversions"]]
        l = crm[["Lead Created Month", "Campaign (last touch)", "Leads"]].rename(
            columns={"Lead Created Month": "Month", "Campaign (last touch)": "Campaign"})
    except (KeyError, TypeError):
        return pd.DataFrame()
    m = p.merge(l, on=["Month", "Campaign"])
    m["_d"] = pd.to_datetime(m["Month"], format="%b %Y", errors="coerce")
    cut = pd.to_datetime(change_month, format="%b %Y")
    m["period"] = (m["_d"] >= cut).map({False: "before", True: "after"})
    g = m.groupby(["Campaign", "period"])[["Platform Conversions", "Leads"]].sum()
    ratio = (g["Platform Conversions"] / g["Leads"]).unstack()
    if not {"before", "after"} <= set(ratio.columns):
        return pd.DataFrame()
    return ratio.dropna().sort_values("after", ascending=False)


def build(path, data_file, changes, signal_alerts, platform, crm, window_days):
    neg = changes[changes["action"].str.contains("negative")] if not changes.empty else changes
    auto = changes[changes["tier"] == AUTO] if not changes.empty else changes
    human = changes[changes["tier"] == HUMAN] if not changes.empty else changes
    monthly = 30 / window_days
    waste_m = neg["cost_90d"].sum() * monthly if not neg.empty else 0
    auto_m = auto["est_monthly_saving"].sum() if not auto.empty else 0

    tiles = [
        ("Wasted on zero-lead terms", _money(waste_m) + "/mo", f"{len(neg)} terms, last {window_days} days"),
        ("Saved by auto-apply", _money(auto_m) + "/mo", f"{len(auto)} negatives, ready to upload"),
        ("Waiting for your approval", f"{len(human)}", "changes, each with a reason"),
        ("Inflated conversion signal", f"{len(signal_alerts)}", "Google campaigns flagged"),
    ]
    P = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>Search Term Guard: weekly dashboard</title>', f"<style>{CSS}</style></head>",
         '<body><div class="viz-root"><div class="wrap">',
         '<header><p class="eyebrow">Relay Cloud · Search Term Guard · weekly report</p>',
         '<h1>Google is paying for searches that never become leads</h1>',
         f'<p class="lede">Every number here is judged on <strong>CRM leads</strong>, not platform conversions. '
         f'Dataset: {_e(data_file)} · generated {date.today():%b %d, %Y}.</p></header>',
         '<section class="tiles">']
    P += [f'<div class="tile"><p class="label">{_e(a)}</p><p class="value">{_e(b)}</p><p class="sub">{_e(c)}</p></div>'
          for a, b, c in tiles]
    P.append("</section>")

    if not neg.empty:
        P += ['<section class="card"><h2>Search terms with zero CRM leads, by 90-day cost</h2>',
              '<p class="note">Blue terms are clear junk (job seekers, free-tool seekers, consumer TTS) and are safe to '
              'block automatically. Orange terms go to a human: they sit in campaigns where the junk is over 40% of '
              'spend, so the real question is whether the campaign should exist. Hover a bar for details.</p>',
              '<div class="legend"><span><i class="sw" style="background:var(--series-1)"></i>Auto-apply</span>'
              '<span><i class="sw" style="background:var(--series-2)"></i>Needs approval</span></div>',
              waste_chart(neg), "</section>"]

    sig = signal_before_after(platform, crm)
    if not sig.empty:
        P += ['<section class="card"><h2>Platform conversions per CRM lead, before and after July 2</h2>',
              '<p class="note">On Jul 2 "Pricing Page View" became a primary Google conversion. Since then Google '
              'reports about 2.5 conversions for every real lead, and Smart Bidding is optimizing toward page views. '
              'Fix (needs approval): set it to Secondary.</p>',
              '<div class="legend"><span><i class="dot" style="background:var(--muted)"></i>Apr–Jun</span>'
              '<span><i class="dot" style="background:var(--series-2)"></i>Jul–Sep</span>'
              '<span>1.0× = one platform conversion per real lead</span></div>',
              signal_chart(sig), "</section>"]

    if not changes.empty:
        P += ['<section class="card"><h2>Every proposed change</h2>',
              '<p class="note">Same rows as <code>proposed_changes.csv</code>. Upload the auto-apply rows with '
              '<code>auto_apply_negatives.csv</code>; approve or reject the rest.</p>',
              '<table><thead><tr><th>Tier</th><th>Action</th><th>Search term</th><th>Campaign</th>'
              '<th class="num">90-day cost</th><th class="num">CRM leads</th><th>Why</th></tr></thead><tbody>']
        for r in changes.itertuples():
            cls = "auto" if r.tier == AUTO else "human"
            P.append(f'<tr><td><span class="chip {cls}">{_e(r.tier)}</span></td><td>{_e(r.action)}</td>'
                     f'<td>{_e(r.term)}</td><td>{_e(r.campaign)}</td><td class="num">{_money(r.cost_90d)}</td>'
                     f'<td class="num">{r.crm_leads}</td><td class="why">{_e(r.reason)}</td></tr>')
        P.append("</tbody></table></section>")

    P.append('<footer>Generated by run.py. Thresholds and patterns live in config.yaml.</footer>'
             "</div></div></body></html>")
    with open(path, "w") as f:
        f.write("\n".join(P))
