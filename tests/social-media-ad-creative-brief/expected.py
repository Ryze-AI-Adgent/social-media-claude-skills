#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/social-media-ad-creative-brief/input/.

Standard library only. Run from any directory:

    python3 -I tests/social-media-ad-creative-brief/expected.py

Prints every own ad with cost per purchase, link CTR, hook rate and its verdict, then the competitor ads
(active, duplicates removed, days running, angles), then checks the key numbers written in expected.md
(OK or MISMATCH). Exit code 1 if any number differs.

Rules are the ones in skills/social-media-ad-creative-brief/SKILL.md (rules of thumb): retargeting is judged
apart from prospecting; an ad needs 10 purchases to be judged on cost per purchase; a pause candidate is an
ad 20% or more above the target with 10+ purchases, or an ad that spent 10 times the target with fewer than
10 purchases and a cost per purchase 1.5 times the target or more; a competitor ad that ran 60 days or more
at capture is "long-running".
"""
import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADS = HERE / "input" / "meta-ads-30d.csv"
LIB = HERE / "input" / "ad-library-sample.csv"
TARGET = 25.0
BUDGET, DAYS, CONCEPTS = 2000, 14, 4
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


ads = list(csv.DictReader(open(ADS, newline="", encoding="utf-8")))
out = []
for a in ads:
    spend, imp, clicks, buys = (float(a["Amount spent (EUR)"]), int(a["Impressions"]), int(a["Link clicks"]),
                                int(a["Purchases"]))
    plays = a["3-second video plays"].strip()
    retarget = any(w in a["Ad set name"].lower() for w in ("retarget", "remarket", "site visitors", "customers"))
    cpp = spend / buys if buys else None
    if retarget:
        v = "separate reference (no retargeting target)"
    elif buys >= 10:
        if cpp <= TARGET:
            v = "under target"
        elif cpp >= 1.2 * TARGET:
            v = "pause candidate"
        else:
            v = "above target, watch"
    else:
        v = "pause candidate (spent 10x target, few purchases)" if spend >= 10 * TARGET and (buys == 0 or cpp >= 1.5 * TARGET) \
            else "too few purchases"
    o = dict(name=a["Ad name"], angle=a["Angle (your tag)"], retarget=retarget, spend=spend, buys=buys,
             cpp=round(cpp, 2) if cpp is not None else None, ctr=round(100 * clicks / imp, 2) if imp else None,
             hook=round(100 * int(plays) / imp, 1) if plays and imp else None,
             v=v)
    out.append(o)
    cpp_text = f"{o['cpp']:.2f}" if o["cpp"] is not None else "n/a"
    ctr_text = f"{o['ctr']:.2f}%" if o["ctr"] is not None else "n/a"
    print(f"{'RT' if retarget else 'PR'}  {o['name']:26} {o['angle']:17} spend {spend:>6.0f}  buys {buys:>3}  "
          f"CPP {cpp_text:>6}  CTR {ctr_text}  hook {o['hook']}  -> {v}")

lib = list(csv.DictReader(open(LIB, newline="", encoding="utf-8")))
active = [r for r in lib if r["Status"] == "Active"]
seen, distinct, dups = set(), [], []
for r in active:
    key = (r["Page"], r["Opening hook"], r["Started running on"])
    if key in seen:
        dups.append(r["Library ID"])
        continue
    seen.add(key)
    r["days"] = (date.fromisoformat(r["Captured on"]) - date.fromisoformat(r["Started running on"])).days
    distinct.append(r)
print()
for r in sorted(distinct, key=lambda r: -r["days"]):
    print(f"  {r['Library ID']} {r['Page']:18} {r['Angle']:19} {r['days']:>3} days  {r['Opening hook']}")
angles = Counter(r["Angle"] for r in distinct)
long_running = [r["Library ID"] for r in sorted(distinct, key=lambda r: -r["days"]) if r["days"] >= 60]
print(" ", dict(angles), "long-running:", long_running, "duplicates:", dups)

pr = [o for o in out if not o["retarget"]]
judged = [o for o in pr if o["buys"] >= 10]
print()
check("own ads", len(ads), 8)
check("retargeting ads judged apart", [o["name"] for o in out if o["retarget"]], ["Static - 15% reminder", "UGC - Lena review RT"])
check("prospecting under target (best first)", [o["name"] for o in sorted(judged, key=lambda o: o["cpp"]) if o["v"] == "under target"],
      ["Static - 15% first bag", "Video - sour coffee fix", "Demo - full pour-over"])
check("cost per purchase static offer", next(o["cpp"] for o in out if o["name"] == "Static - 15% first bag"), 22.22)
check("cost per purchase sour fix", next(o["cpp"] for o in out if o["name"] == "Video - sour coffee fix"), 22.45)
check("cost per purchase demo", next(o["cpp"] for o in out if o["name"] == "Demo - full pour-over"), 23.08)
check("best prospecting link CTR", max(pr, key=lambda o: o["ctr"])["name"], "Video - sour coffee fix")
check("sour fix CTR and hook rate", (next(o["ctr"] for o in out if o["name"] == "Video - sour coffee fix"),
                                     next(o["hook"] for o in out if o["name"] == "Video - sour coffee fix")), (2.1, 35.0))
check("pause candidates", [o["name"] for o in out if o["v"].startswith("pause")],
      ["UGC - Lena review", "Carousel - bestsellers", "Video - founder story"])
check("UGC cost per purchase", next(o["cpp"] for o in out if o["name"] == "UGC - Lena review"), 30.0)
check("library rows / active / distinct active", (len(lib), len(active), len(distinct)), (12, 11, 10))
check("duplicate library ads", dups, ["LIB-1002"])
check("angles among distinct active ads", angles.most_common(2), [("brew demonstration", 4), ("bundle offer", 3)])
check("long-running (60+ days)", long_running, ["LIB-2001", "LIB-1001", "LIB-3001"])
check("days running LIB-2001", next(r["days"] for r in distinct if r["Library ID"] == "LIB-2001"), 99)
check("test budget per concept and per day", (BUDGET / CONCEPTS, round(BUDGET / CONCEPTS / DAYS, 2)), (500.0, 35.71))
check("purchases per concept at target", int(BUDGET / CONCEPTS / TARGET), 20)
sys.exit(0 if all(results) else 1)
