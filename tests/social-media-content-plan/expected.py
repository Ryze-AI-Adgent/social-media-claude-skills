#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/social-media-content-plan/input/.

Standard library only. Run from any directory:

    python3 -I tests/social-media-content-plan/expected.py

Groups the GA4 sources into social channels (rules from skills/social-media-content-plan/SKILL.md), prints
sessions, engaged sessions and key events per channel, then checks the time budget of the expected plan
(OK or MISMATCH). Exit code 1 if any number differs.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
GA4 = HERE / "input" / "ga4-traffic-28d.csv"
RULES = [("instagram", "Instagram"), ("linkedin", "LinkedIn"), ("lnkd.in", "LinkedIn"), ("facebook", "Facebook"),
         ("tiktok", "TikTok"), ("pinterest", "Pinterest")]
BUDGET = 5 * 60  # minutes per week, from the brief
MINUTES = {"Instagram Reel": 120, "Instagram carousel": 75, "LinkedIn post": 40, "TikTok cut from a Reel": 25,
           "new TikTok video": 90, "Facebook post": 15}
PLAN = ["LinkedIn post", "Instagram carousel", "Instagram Reel", "TikTok cut from a Reel", "Facebook post"]
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


rows = list(csv.DictReader(open(GA4, newline="", encoding="utf-8")))
ch = defaultdict(lambda: [0, 0, 0])
other = 0
for r in rows:
    src = r["Session source / medium"].lower()
    name = next((c for k, c in RULES if k in src), None)
    if name is None:
        other += int(r["Sessions"])
        continue
    for i, col in enumerate(("Sessions", "Engaged sessions", "Key events")):
        ch[name][i] += int(r[col])
stats = {}
for name, (s, e, k) in sorted(ch.items(), key=lambda kv: -kv[1][0]):
    stats[name] = (s, e, k, round(100 * e / s, 1), round(100 * k / s, 2))
    print(f"{name:10} sessions {s:>4}  engaged {e:>4} ({100 * e / s:.1f}%)  key events {k:>3}  per 100 sessions {100 * k / s:.2f}")
total = sum(int(r["Sessions"]) for r in rows)
social = sum(v[0] for v in ch.values())
print(f"all sources {total}, social {social} ({100 * social / total:.1f}%), not social {other}")

used = sum(MINUTES[p] for p in PLAN)
print(f"plan uses {used} of {BUDGET} minutes")
check("Instagram (3 sources)", stats["Instagram"][:3], (700, 437, 20))
check("LinkedIn (3 sources)", stats["LinkedIn"][:3], (280, 204, 12))
check("Facebook (3 sources)", stats["Facebook"][:3], (250, 129, 4))
check("TikTok (2 sources)", stats["TikTok"][:3], (85, 37, 0))
check("key events per 100 sessions IG / LI / FB / TT",
      tuple(stats[c][4] for c in ("Instagram", "LinkedIn", "Facebook", "TikTok")), (2.86, 4.29, 1.6, 0.0))
check("Pinterest sessions (not a planned channel)", stats["Pinterest"][0], 12)
check("social share of all sessions", round(100 * social / total, 1), 18.5)
check("plan minutes", used, 275)
check("minutes left", BUDGET - used, 25)
check("new TikTok video would overrun", used - MINUTES["TikTok cut from a Reel"] + MINUTES["new TikTok video"] > BUDGET, True)
sys.exit(0 if all(results) else 1)
