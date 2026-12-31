"""Charts for what-is-driving-cpi, redrawn in the new site design.

Follows ~/.claude/d4tp-process/CHARTS.md, "Rebuilding an older chart": only the
look changes. The post is about September 2026, and data/processed now runs
through November, so every number comes from the CSVs saved with the published
charts (posts/what-is-driving-cpi/images/numbers). The two 10-year averages come
from the saved September snapshot, data/processed/post/contrib_2026-09.json.

Each chart writes a PNG, a CSV (date, value, series) and a .meta.json to
posts/what-is-driving-cpi/images/v2/. The cover is an illustration and stays.

    .venv/bin/python scripts/charts_v2.py
"""
from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402

d4.use()

ROOT = Path(__file__).resolve().parents[1]
NUM = ROOT / "posts/what-is-driving-cpi/images/numbers"
OUT = ROOT / "posts/what-is-driving-cpi/images/v2"
SNAPSHOT = ROOT / "data/processed/post/contrib_2026-09.json"
MONTH = "2026-09"
BLS = "U.S. Bureau of Labor Statistics"
OURS = BLS + "; contributions computed by Data 4 The People"
METHOD = "https://github.com/Data4ThePeople/CPI_analysis/blob/main/DATASETS.md"
BLUE, BLUE_TEXT = d4.SERIES[0], d4.SERIES_TEXT[0]
ORANGE, ORANGE_TEXT = d4.SERIES[1], d4.SERIES_TEXT[1]
UP, DOWN = d4.DIVERGING[0], d4.DIVERGING[2]          # dark orange adds to inflation, blue takes away
UP_TEXT, DOWN_TEXT = d4.SERIES_TEXT[6], d4.SERIES_TEXT[0]
GRAY, MUTED = d4.CONTEXT, d4.TEXT_MUTED
BOLD = {"fontweight": "semibold"}

# The short names the published charts use, with line breaks for the longest.
SHORT = {
    "Owners' equivalent rent of primary residence": "Owners' equivalent rent",
    "Other lodging away from home including hotels and motels": "Hotels and motels",
    "Telephone hardware, calculators, and other consumer information items": "Phones and other info devices",
    "Club membership for shopping clubs, fraternal, or other organizations, or participant sports fees":
        "Club memberships\nand sports fees",
    "Full service meals and snacks": "Full-service restaurant meals",
    "Limited service meals and snacks": "Fast food and takeout",
    "Motor vehicle maintenance and servicing": "Car maintenance",
    "Moving, storage, freight expense": "Moving and storage",
    "Gasoline (all types)": "Gasoline",
    "Computers, peripherals, and smart home assistants": "Computers, peripherals,\nand smart home assistants",
    "Computer software and accessories": "Computer software\nand accessories",
    "Other uncooked poultry including turkey": "Other uncooked poultry\nincluding turkey",
    "Gardening and lawncare services": "Gardening and\nlawncare services",
}


def short(name):
    return SHORT.get(name, name)


def minus(s):
    return s.replace("-", "\u2212")


def pct(v, dec=1):
    return minus(f"{v:+.{dec}f}%")


def pts(v):
    """Percentage points: two decimals, three when the value rounds below 0.01."""
    return minus(f"{v:+.2f}" if abs(v) >= 0.01 else f"{v:+.3f}")


def xpos(ym):
    return int(ym[:4]) + (int(ym[5:]) - 1) / 12


def with_gap(months, *cols):
    """Break the lines at a missing month (October 2025)."""
    xs, out = [], [[] for _ in cols]
    for i, m in enumerate(months):
        if xs and xpos(m) - xs[-1] > 1.5 / 12:
            xs.append(float("nan"))
            for o in out:
                o.append(float("nan"))
        xs.append(xpos(m))
        for o, c in zip(out, cols):
            o.append(c[i])
    return [xs] + out


def read(stem):
    with open(NUM / f"{stem}.csv", newline="") as fh:
        return list(csv.DictReader(fh))


def out(fig, stem, rows, *, source=OURS, width="column", **meta):
    d4.save(fig, OUT / f"{stem}.png")
    plt.close(fig)
    with open(OUT / f"{stem}.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["date", "value", "series"])
        w.writerows(rows)
    d4.write_meta(OUT / stem, source=source, width=width, data_through=MONTH, cadence="monthly", method_link=METHOD,
                  **meta)


def words(fig, height, items, x=0.02, size=d4.NOTE_PT):
    """A legend of colored words along the top."""
    r = fig.canvas.get_renderer()
    for word, color in items:
        t = fig.text(x, 1 - 34 / height, word, fontsize=size, color=color, va="top", **BOLD)
        x += t.get_window_extent(r).width / fig.bbox.width + 0.035


def table_bars(height, rows, axis, lim, *, col=None, head=None, legend=(), foot=30):
    """Rows of label, one column of numbers, and a bar. rows = [(label, column, left, width, color, text, strong)]."""
    top = 60 + (60 if legend else 0) + (90 if head else 0)
    fig = plt.figure(figsize=(8, height / d4.DPI), dpi=d4.DPI)
    w = axis[1] - axis[0]
    ax = fig.add_axes([axis[0], foot / height, w, 1 - (top + foot) / height])
    n, tr = len(rows), ax.get_yaxis_transform()
    for i, (name, cell, left, v, color, txt, strong) in enumerate(rows):
        y, bold = n - 1 - i, BOLD if strong else {}
        ax.barh(y, abs(v), left=left if v >= 0 else left + v, height=0.66, color=color)
        ax.annotate(txt, (left + v, y), xytext=(5 if v >= 0 else -5, 0), textcoords="offset points", va="center",
                    ha="left" if v >= 0 else "right", fontsize=d4.NOTE_PT, **bold)
        ax.text((0.02 - axis[0]) / w, y, name, transform=tr, va="center", fontsize=d4.NOTE_PT, linespacing=1.0, **bold)
        if cell:
            ax.text((col - axis[0]) / w, y, cell, transform=tr, va="center", ha="right", fontsize=d4.NOTE_PT,
                    color=MUTED, **bold)
    if head:
        fig.text(col, 1 - (top - 12) / height, head, ha="right", va="bottom", fontsize=d4.NOTE_PT, color=MUTED,
                 linespacing=1.1)
    words(fig, height, legend)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlim(*lim)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    ax.axvline(0, color=MUTED, lw=1, zorder=0.5)
    return fig, ax


def tieout():
    rows = read("01-tieout")
    months = [r["month"] for r in rows]
    fig = plt.figure(figsize=(8, 6.75), dpi=d4.DPI)
    words(fig, 1350, [("Published by BLS", MUTED), ("Sum of our items", BLUE_TEXT)], x=0.095, size=d4.LABEL_PT)
    for k, (name, a, b) in enumerate((("Headline", "published_headline", "items_headline"),
                                      ("Core (less food and energy)", "published_core", "items_core"))):
        ax = fig.add_axes([0.095, 0.51 - 0.43 * k, 0.885, 0.365])
        xs, line, dots = with_gap(months, [float(r[a]) for r in rows], [float(r[b]) for r in rows])
        ax.plot(xs, line, color=GRAY, lw=2, zorder=2)
        ax.scatter(xs, dots, s=17, color=BLUE, zorder=3, edgecolors=d4.BG, linewidths=0.5)
        ax.set_ylim(-0.5, 10)
        ax.set_yticks(range(0, 11, 2), [f"{t}%" for t in range(0, 11, 2)])
        ax.set_xlim(2016.6, 2026.9)
        ax.set_xticks(range(2017, 2027, 2), [str(y) for y in range(2017, 2027, 2)] if k else [""] * 5)
        ax.text(2016.75, 9.3, name, fontsize=d4.LABEL_PT, va="top", **BOLD)
    out(fig, "01-tieout", [(r["month"], r[c], c) for c in list(rows[0])[1:] for r in rows],
        title="Our items add up to the published rate, every month",
        caption="12-month change. Lines are the rates BLS publishes; dots are the sum of our item contributions. BLS "
                "did not publish October 2025.",
        alt="Two line charts, headline CPI on top and core CPI below, October 2016 to September 2026. In each, a gray "
            "line shows the 12-month inflation rate BLS publishes and blue dots show the sum of our item "
            "contributions. The dots sit on the line in every month, including the rise to a 9.1% headline peak in "
            "June 2022. There is a break at October 2025, which BLS did not publish.")


def waterfall(stem, total_name, **meta):
    steps, rows, run = read(stem), [], 0.0
    for s in steps:
        v, name, total = float(s["contrib_pts"]), s["step"], s["step"] == "All items"
        color = d4.TEXT if total else GRAY if name.startswith("The other") else UP if v >= 0 else DOWN
        rows.append((total_name if total else name, "", 0.0 if total else run, v, color, pts(v), total))
        run += 0 if total else v
    assert abs(run - float(steps[-1]["contrib_pts"])) < 2e-5
    peak = max(float(s["running_total_pts"]) for s in steps)
    fig, ax = table_bars(1200, rows, (0.40, 0.985), (0, peak * 1.17),
                         legend=[("Pushed up", UP_TEXT), ("Pulled down", DOWN_TEXT), ("Everything else", MUTED)])
    n, run = len(steps), 0.0
    for i, s in enumerate(steps[:-1]):               # thin steps from one bar to the next
        run += float(s["contrib_pts"])
        ax.plot([run, run], [n - 1 - i - 0.33, n - 2 - i + 0.33], color=GRAY, lw=0.9)
    out(fig, stem, [(MONTH, s["contrib_pts"], total_name if s["step"] == "All items" else s["step"]) for s in steps],
        **meta)


def fastest():
    d = read("04-fastest-rising")
    rows = []
    for r in d:
        share = float(r["weight_pct"])
        energy = r["group"] == "Energy"
        rows.append((short(r["item"]), f"{share:.2f}%" if share >= 0.005 else "under 0.01%", 0.0, float(r["yoy_pct"]),
                     ORANGE if energy else UP, pct(float(r["yoy_pct"])), False))
    fig, _ = table_bars(1650, rows, (0.60, 0.985), (0, 104), col=0.58, head="Share of\nspending", foot=100,
                        legend=[("Energy", ORANGE_TEXT), ("Other items", UP_TEXT)])
    out(fig, "04-fastest-rising",
        [(MONTH, r["yoy_pct"], f"{r['item']}, 12-month price change") for r in d]
        + [(MONTH, r["weight_pct"], f"{r['item']}, share of spending") for r in d], source=BLS,
        title="The 15 items whose prices rose the most, September 2026",
        caption="12-month price change, September 2026. Only items with their own published BLS index.",
        alt="Bar chart of the 15 items whose prices rose the most over the 12 months to September 2026. Fuel oil rose "
            "74.2%, other motor fuels 60.9% and gasoline 34.2%, all energy items. Computer software and accessories "
            "rose 28.4% and airline fares 22.4%. The rest rose between 8.4% and 16.2%. Most are small shares of "
            "spending; gasoline (2.98%) and airline fares (0.88%) are the largest.")


def ranked(stem, color, axis, lim, col, legend, **meta):
    d = read(stem)
    rows = [(short(r["item"]), pct(float(r["yoy_pct"])), 0.0, float(r["contrib_pts"]), color(r["item"]),
             pts(float(r["contrib_pts"])), r["item"] in ("Health insurance", "Prescription drugs")) for r in d]
    fig, _ = table_bars(1650, rows, axis, lim, col=col, head="12-month\nprice change", legend=legend, foot=100)
    out(fig, stem, [(MONTH, r["contrib_pts"], f"{r['item']}, contribution") for r in d]
        + [(MONTH, r["yoy_pct"], f"{r['item']}, 12-month price change") for r in d],
        caption="Contribution to the 12-month change in headline CPI, in percentage points.", **meta)


def history():
    d = read("07-health-insurance-rx-history")
    w = json.loads(SNAPSHOT.read_text())["whatif"]
    fig, ax = d4.figure(1600, 1100)
    d4.zero_line(ax)
    end = xpos(MONTH)
    rows = [(r["month"], r["yoy_pct"], {"SEME": "Health insurance", "SEMF01": "Prescription drugs"}[r["series"]])
            for r in d]
    for code, name, color, tcolor, y_last, y_avg in (("SEME", "Health insurance", BLUE, BLUE_TEXT, -9.8, 5.8),
                                                     ("SEMF01", "Prescription drugs", ORANGE, ORANGE_TEXT, -4.7, 0.9)):
        s = [r for r in d if r["series"] == code]
        xs, ys = with_gap([r["month"] for r in s], [float(r["yoy_pct"]) for r in s])
        avg = w[code]["avg10"]
        ax.plot(xs, ys, color=color, zorder=3)
        ax.plot([2015, end], [avg, avg], color=color, lw=1.6, ls=(0, (4, 3)), zorder=2)
        for y, text, kw in ((y_last, pct(ys[-1]), BOLD), (y_avg, f"Average {avg:+.2f}%", {})):
            ax.annotate(text, (end, y), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.NOTE_PT,
                        color=tcolor, annotation_clip=False, **kw)
        rows.append(("2015-09 to 2025-09", avg, f"{name}, 10-year average"))
        ax.plot([], [], color=color, label=name)
    ax.set_xlim(2015, end + 0.08)
    vals = [float(r["yoy_pct"]) for r in d]
    ax.set_ylim(min(vals) - 4, max(vals) + 4)
    ax.set_yticks(range(-40, 31, 10), [pct(t, 0) if t else "0%" for t in range(-40, 31, 10)])
    ax.set_xticks(range(2015, 2027, 2))
    leg = ax.legend(*zip(*[(h, t) for h, t in zip(*ax.get_legend_handles_labels())]), loc="lower left",
                    bbox_to_anchor=(0, 1.0), ncol=2, handlelength=0, handletextpad=0, columnspacing=1.6,
                    borderaxespad=0.3, prop={"size": d4.LABEL_PT, "weight": "semibold"})
    for h, t, c in zip(leg.get_lines(), leg.get_texts(), (BLUE_TEXT, ORANGE_TEXT)):
        h.set_visible(False)
        t.set_color(c)
    out(fig, "07-health-insurance-rx-history", rows, source=BLS,
        title="Health insurance and prescription drugs, 12-month change",
        caption="12-month price change. The 10-year average is the mean of the September-to-September changes from "
                "2015-16 through 2024-25.",
        alt="Line chart of the 12-month change in health insurance and prescription drug prices, January 2015 to "
            "September 2026. Health insurance, in blue, swings widely, from about plus 28% to about minus 37% between "
            "2019 and 2023, and ends at minus 9.0%. Its 10-year average is plus 3.55%. Prescription drugs, in orange, "
            "move in a narrower band and end at minus 4.5%, against a 10-year average of plus 1.71%. There is a gap at "
            "October 2025.")


def whatif():
    d = read("08-whatif")
    fig = plt.figure(figsize=(8, 4.25), dpi=d4.DPI)
    ax = fig.add_axes([0.23, 0.03, 0.74, 0.82])
    words(fig, 850, [("As published", MUTED), ("With 10-year averages", BLUE_TEXT)], x=0.23, size=d4.LABEL_PT)
    for k, r in enumerate(d):
        for v, dy, color in ((float(r["published_pct"]), 0.18, GRAY), (float(r["whatif_pct"]), -0.18, BLUE)):
            ax.barh(1 - k + dy, v, height=0.34, color=color)
            ax.annotate(f"{v:.2f}%", (v, 1 - k + dy), xytext=(6, 0), textcoords="offset points", va="center",
                        fontsize=d4.TICK_PT, **BOLD)
        name = r["measure"].replace(" (less food and energy)", "\n(less food\nand energy)")
        ax.text(-0.08, 1 - k, name, ha="right", va="center", fontsize=d4.TICK_PT, linespacing=1.15, **BOLD)
    ax.set_xlim(0, 4.5)
    ax.set_ylim(-0.5, 1.5)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    ax.axvline(0, color=MUTED, lw=1)
    out(fig, "08-whatif", [(MONTH, r[c], f"{r['measure']}, {n}") for r in d for c, n in
                           (("published_pct", "as published"), ("whatif_pct", "with 10-year averages"))],
        source=BLS + "; calculation by Data 4 The People",
        title="Inflation with both items at their usual pace",
        caption="What-if: health insurance at +3.55% and prescription drugs at +1.71%, all other items as published.",
        alt="Bar chart comparing published inflation, in gray, with a what-if, in blue, for September 2026. Headline "
            "CPI was 3.74% as published and would be 3.91% if health insurance and prescription drugs had risen at "
            "their 10-year averages. Core CPI was 2.56% as published and would be 2.78%.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tieout()
    waterfall("02-waterfall", "All items",
              title="What added up to 3.7% inflation, September 2026",
              caption="Each bar is the item's contribution to the 12-month change in headline CPI, in percentage points.",
              alt="Waterfall chart of what added up to 3.7% headline inflation in September 2026. Gasoline added 1.09 "
                  "percentage points, owners' equivalent rent 0.82, rent of primary residence 0.21, airline fares "
                  "0.20, hospital services 0.12 and electricity 0.11. The other 194 items added 1.50 points together. "
                  "Motor vehicle insurance took away 0.14 points, health insurance 0.08, phones and other information "
                  "devices 0.06 and prescription drugs 0.04. The total is 3.74 points.")
    waterfall("03-waterfall-core", "All core items",
              title="What added up to 2.6% core inflation, September 2026",
              caption="Each bar is the item's contribution to the 12-month change in core CPI (less food and energy), "
                      "in percentage points.",
              alt="Waterfall chart of what added up to 2.6% core inflation in September 2026. Owners' equivalent rent "
                  "added 1.02 percentage points, rent of primary residence 0.27, airline fares 0.25, hospital services "
                  "0.15, hotels and motels 0.07 and dental services 0.07. The other 130 core items added 1.13 points "
                  "together. Motor vehicle insurance took away 0.17 points, health insurance 0.10, phones and other "
                  "information devices 0.07 and prescription drugs 0.05. The total is 2.56 points.")
    fastest()
    ranked("05-top-adders", lambda n: UP, (0.60, 0.985), (0, 1.36), 0.58, (),
           title="The 15 items that added the most to inflation",
           alt="Bar chart of the 15 items that added the most to 12-month headline inflation in September 2026, led by "
               "gasoline at 1.09 percentage points, owners' equivalent rent at 0.82, rent at 0.21 and airline fares at "
               "0.20.")
    mark = {"Health insurance": BLUE, "Prescription drugs": ORANGE}
    ranked("06-top-subtractors", lambda n: mark.get(n, GRAY), (0.60, 0.98), (-0.184, 0), 0.58,
           [("Health insurance", BLUE_TEXT), ("Prescription drugs", ORANGE_TEXT), ("Other items", MUTED)],
           title="The 15 items that pulled inflation down the most",
           alt="Bar chart of the 15 items that pulled 12-month headline inflation down the most in September 2026, led "
               "by motor vehicle insurance at minus 0.14 percentage points. Health insurance, at minus 0.08, is in "
               "blue, and prescription drugs, at minus 0.04, are in orange.")
    history()
    whatif()


if __name__ == "__main__":
    main()
