"""Check the post's own words against the latest month's data.

    python post_tieout.py [path/to/POST.md]

Run after build.py and tieout.py, and before every Prismic push. Exits 1 on any
problem.

tieout.py checks the balloon and the September 2026 charts; nothing there reads
POST.md. After the balloon moved to November 2026, the "right now" answers kept
September's numbers. This script:
1. writes each current-month fact from the data and looks for it, word for word,
   in every section that states it;
2. fails on any number in the swept FAQ answers that no fact here accounts for;
3. checks that the dataset fields in the front matter end at the latest month;
4. prints a note when an item named in the answers has no published index of its
   own that month, because its price change is then our estimate, not BLS's.

It does not check the September 2026 analysis, the subtitle, the meta
description or the alt text.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

from common import PROCESSED, ROOT, SLUG, TARGET

MONTHS = ("January February March April May June July August September October "
          "November December").split()
SHELTER = {"Rent of primary residence", "Housing at school, excluding board",
           "Other lodging away from home including hotels and motels",
           "Owners' equivalent rent of primary residence",
           "Unsampled owners' equivalent rent of secondary residences",
           "Tenants' and household insurance"}
GAS = "Gasoline (all types)"
OER = "Owners' equivalent rent of primary residence"
# Plain names used in the post. A new top item stops the check until it is named.
NAMES = {
    "Used cars and trucks": "used cars and trucks",
    "Motor vehicle insurance": "motor vehicle insurance",
    "Health insurance": "health insurance",
    "Telephone hardware, calculators, and other consumer information items": "phones and similar devices",
    "Prescription drugs": "prescription drugs",
    "Airline fares": "Airline fares",
    "Hospital services": "hospital services",
}


def name(item):
    if item["name"] not in NAMES:
        raise SystemExit(f"FAIL: add a plain name for {item['name']!r} to NAMES")
    return NAMES[item["name"]]


def section(text, heading):
    m = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^#|\Z)", text, re.M | re.S)
    if not m:
        raise SystemExit(f"FAIL: section not found: {heading}")
    return m.group(1)


def facts():
    """({heading: [facts]}, headings to sweep, items named in the answers)"""
    month = f"{TARGET[0]}-{TARGET[1]:02d}"
    label = f"{MONTHS[TARGET[1] - 1]} {TARGET[0]}"
    s = next(r for r in csv.DictReader(open(PROCESSED / "monthly_summary.csv")) if r["month"] == month)
    items = [r for r in csv.DictReader(open(PROCESSED / "monthly_items.csv")) if r["month"] == month]
    for r in items:
        for k in ("contrib", "contrib_core", "yoy", "weight_base"):
            r[k] = float(r[k] or 0)
    by = {r["name"]: r for r in items}
    if not SHELTER <= by.keys():
        raise SystemExit(f"FAIL: shelter items not in the data: {SHELTER - by.keys()}")
    head, core = float(s["published_headline"]), float(s["published_core"])
    gas, oer = by[GAS], by[OER]
    sh = sum(by[n]["contrib"] for n in SHELTER)
    sh_core = sum(by[n]["contrib_core"] for n in SHELTER)
    items.sort(key=lambda r: r["contrib"])
    low = items[:4]
    neg = [r for r in items if r["contrib"] < 0]
    core2 = sorted((r for r in items if r["name"] not in SHELTER), key=lambda r: -r["contrib_core"])[:2]
    move = lambda v: f"{'up' if v > 0 else 'down'} {abs(v):.1f}%"
    pts = lambda v: f"{abs(v):.2f}"
    join = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1]

    first, second = ("shelter", "gasoline") if sh > gas["contrib"] else ("gasoline", "shelter")
    want = {
        "### What is driving CPI inflation right now?": [
            f"In {label}, {first} and {second} did most of the work.",
            f"added {pts(sh)} points of the {head:.1f}% rise in headline CPI.",
            f"Gasoline, {move(gas['yoy'])} from a year earlier, added {pts(gas['contrib'])} points.",
            f"Together they account for {100 * (sh + gas['contrib']) / head:.0f}% of the increase."],
        "### What is driving core CPI?": [
            f"In {label}, shelter added {pts(sh_core)} of the {core:.2f} points in core CPI, or {100 * sh_core / core:.0f}%.",
            f"Owners' equivalent rent alone added {pts(oer['contrib_core'])} points.",
            f"{name(core2[0])} added {pts(core2[0]['contrib_core'])} and {name(core2[1])} {pts(core2[1]['contrib_core'])}."],
        "### What is pulling CPI down?": [
            f"In {label}, " + join([f"{name(r)} ({move(r['yoy'])})" for r in low])
            + " pulled headline CPI down the most, by " + join([pts(r["contrib"]) for r in low]) + " points.",
            f"In all, {len(neg)} items pulled the rate down, by {pts(sum(r['contrib'] for r in neg))} points."],
        "### How much does gasoline add to CPI?": [
            f"In {label}, gasoline added {pts(gas['contrib'])} percentage points to the {head:.1f}% rise in headline CPI, "
            f"or {100 * gas['contrib'] / head:.0f}% of it.",
            f"Gasoline was about {gas['weight_base']:.0f}% of consumer spending in the CPI a year earlier, "
            f"but its price rose {gas['yoy']:.1f}%."],
        "### What is the difference between headline and core CPI?": [
            f"In {label}, headline CPI was up {head:.1f}% and core was up {core:.1f}%."],
    }
    sweep = list(want)
    want["## How to read the balloon"] = [f"into its {len(items)} most detailed items",
                                          "The balloon opens on the latest month."]
    return want, sweep, low + core2 + [gas, oer], month, label


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "posts" / SLUG / "POST.md"
    text = path.read_text()
    want, sweep, named, month, label = facts()
    problems = checked = 0
    want_front = {"dataset_name": f"to {label}", "dataset_description": f"to {label}", "temporal": f"/{month}"}
    for field, w in want_front.items():
        checked += 1
        m = re.search(rf"^{field}: (.*)$", text, re.M)
        if not m or w not in m.group(1):
            problems += 1
            print(f"MISSING  front matter {field}: should contain {w!r}")
    for heading, fs in want.items():
        body = left = section(text, heading)
        for f in fs:
            checked += 1
            if f in body:
                left = left.replace(f, " ")
            else:
                problems += 1
                print(f"MISSING  {heading}\n         data says: {f}")
        if heading in sweep:
            for n in re.findall(r"\d[\d.,]*%?", re.sub(r"\b12-month\b", " ", left)):
                problems += 1
                print(f"UNCHECKED  {heading}: {n!r} is not backed by any fact in this script")
    for r in named:
        if r["own_index"] != "True":
            print(f"NOTE  {r['name']} has no published 12-month change for {label}; "
                  f"{r['yoy']:.1f}% is our estimate from {r['index_from']}. Say so in the post.")
    print(f"{path.name}: {checked} facts for {label}, {problems} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
