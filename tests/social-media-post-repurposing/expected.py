#!/usr/bin/env python3
"""Recalculate the checkable parts of expected.md from tests/social-media-post-repurposing/input/.

Standard library only. Run from any directory:

    python3 -I tests/social-media-post-repurposing/expected.py

The written posts differ from run to run, so this script checks what must not differ: the numbers of the
source article (ratios and grams agree with each other), the two claims that must be left out (a statistic
with no named source, a health claim the brief forbids), and the tagged link for each post ID built from the
brief's tracking rule. Prints OK or MISMATCH for each; exit code 1 if any differs.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTICLE = (HERE / "input" / "source-article.md").read_text(encoding="utf-8")
BRIEF = (HERE / "input" / "brief.md").read_text(encoding="utf-8")
PAGE = "fernhill.example/blog/pour-over"
POSTS = [("LI01", "linkedin", "LinkedIn post"), ("IG01", "instagram", "Instagram carousel"),
         ("RL01", "instagram", "Instagram Reel"), ("TT01", "tiktok", "TikTok video, same script"),
         ("TH01", "threads", "Threads post")]
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


sentences = re.split(r"(?<=[.!?])\s+", ARTICLE.replace("\n", " "))
stat = [s for s in sentences if re.search(r"\b(19|20)\d{2}\b.*\bstudy\b|\bstudy\b.*\d+%", s, re.I)]
health = [s for s in sentences if re.search(r"digest|health|immun|heart|weight", s, re.I)]
print("statistic without a named source:", stat)
print("health claim:", health)

check("1:16 for one mug (15 g coffee, 240 g water)", 240 / 15, 16.0)
check("1:15 fix (16 g coffee, 240 g water)", 240 / 16, 15.0)
check("bloom water and wait", ("45 g" in ARTICLE, "30 seconds" in ARTICLE), (True, True))
check("brew time stated", "3:00 to 3:30" in ARTICLE, True)
check("water temperature stated", "92 to 96" in ARTICLE, True)
check("unsourced statistic found", len(stat), 1)
check("unsourced statistic is the 2019 / 70% sentence", "70%" in stat[0], True)
check("health claim found", len(health), 1)
check("brief forbids health claims", "health benefits" in BRIEF, True)
links = [f"{PAGE}?utm_source={src}&utm_medium=social&utm_campaign=pour-over-guide&utm_content={pid}"
         for pid, src, _ in POSTS]
for l in links:
    print("  ", l)
check("tagged links (one per post ID)", len(set(links)), 5)
check("LinkedIn link", links[0],
      "fernhill.example/blog/pour-over?utm_source=linkedin&utm_medium=social&utm_campaign=pour-over-guide&utm_content=LI01")
sys.exit(0 if all(results) else 1)
