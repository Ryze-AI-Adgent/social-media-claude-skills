#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/social-media-performance-review/input/.

Standard library only. Run from any directory:

    python3 -I tests/social-media-performance-review/expected.py

Prints every post with its set-aside rule or rate, every pattern verdict and the GA4 join, then checks the
key numbers written in expected.md (OK or MISMATCH). Exit code 1 if any number differs.

Rules are the ones in skills/social-media-performance-review/SKILL.md (rules of thumb): set aside boosted
posts, posts measured at another age than the rest of their group, and posts with less than 25% of the
group's median exposure; a group needs 5 comparable posts; a pattern needs 2 posts; 1.3x the group median
or more is "works better", 0.7x or less is "works worse".
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
POSTS = HERE / "input" / "posts-60d.csv"
GA4 = HERE / "input" / "ga4-sessions-by-post.csv"
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


rows = list(csv.DictReader(open(POSTS, newline="", encoding="utf-8")))
groups = defaultdict(list)
for r in rows:
    r["exp"] = int(r["Exposure"])
    r["goal"] = int(r["Goal actions"])
    r["age"] = int(r["Age at snapshot (days)"])
    r["clicks"] = int(r["Link clicks"]) if r["Link clicks"].strip() else None
    groups[(r["Channel"], r["Format"])].append(r)

aside = {}
for g, posts in groups.items():
    for r in posts:
        if r["Boosted"].strip().lower() == "yes":
            aside[r["Post ID"]] = "boosted"
    left = [r for r in posts if r["Post ID"] not in aside]
    common_age = Counter(r["age"] for r in left).most_common(1)[0][0]
    for r in left:
        if r["age"] != common_age:
            aside[r["Post ID"]] = f"age {r['age']} days (group: {common_age})"
    left = [r for r in posts if r["Post ID"] not in aside]
    med_exp = median(r["exp"] for r in left)
    for r in left:
        if r["exp"] < 0.25 * med_exp:
            aside[r["Post ID"]] = f"low exposure {r['exp']} (< 25% of median {med_exp:g})"

verdicts = {}
group_medians = {}
for g, posts in sorted(groups.items()):
    comp = [r for r in posts if r["Post ID"] not in aside]
    for r in comp:
        r["rate"] = 100 * r["goal"] / r["exp"]
    print(f"\n{g[0]} {g[1]}: {len(comp)} comparable posts")
    for r in posts:
        why = aside.get(r["Post ID"])
        print(f"  {r['Post ID']:4} {r['Pattern']:18} " + (f"set aside: {why}" if why else f"rate {r['rate']:.2f}%"))
    if len(comp) < 5:
        print("  -> too few posts to compare")
        verdicts[g] = "too few"
        continue
    med = median(r["rate"] for r in comp)
    group_medians[g] = round(med, 2)
    print(f"  median rate {med:.2f}%")
    by_pat = defaultdict(list)
    for r in comp:
        by_pat[r["Pattern"]].append(r["rate"])
    for p, rates in sorted(by_pat.items()):
        if len(rates) < 2:
            v = "one post"
        else:
            idx = (sum(rates) / len(rates)) / med
            v = "works better" if idx >= 1.3 else "works worse" if idx <= 0.7 else "about the same"
            v += f" ({idx:.2f}x, mean {sum(rates) / len(rates):.2f}%)"
        verdicts[(g[0], g[1], p)] = v
        print(f"    {p:18} {len(rates)} posts  {v}")

# GA4 join on utm_content (Session manual ad content) = Post ID
ga = list(csv.DictReader(open(GA4, newline="", encoding="utf-8")))
by_id = {r["Session manual ad content"]: r for r in ga if r["Session manual ad content"] != "(not set)"}
untagged = {r["Session source / medium"]: int(r["Sessions"]) for r in ga if r["Session manual ad content"] == "(not set)"}
print("\nGA4 join")
low_landing, no_sessions = [], []
for r in rows:
    if r["clicks"] is None:
        continue
    s = by_id.get(r["Post ID"])
    if not s:
        no_sessions.append(r["Post ID"])
        print(f"  {r['Post ID']}: {r['clicks']} link clicks, no tagged sessions")
        continue
    sess = int(s["Sessions"])
    share = sess / r["clicks"]
    if r["clicks"] >= 20 and share < 0.5:
        low_landing.append(r["Post ID"])
    print(f"  {r['Post ID']}: {r['clicks']} clicks, {sess} sessions ({share:.0%}), key events {s['Key events']}")
tagged_li = sum(int(by_id[k]["Sessions"]) for k in by_id if k.startswith("L"))
tagged_fb = sum(int(by_id[k]["Sessions"]) for k in by_id if k.startswith("F"))
print(f"  untagged: {untagged}")

check("posts in file", len(rows), 30)
check("set aside", sorted(aside), ["L07", "R08", "R09"])
check("Instagram Reel median rate", group_medians[("Instagram", "Reel")], 2.19)
check("brew-guide Reels", verdicts[("Instagram", "Reel", "brew-guide")].split(" (")[0], "works better")
check("brew-guide index", verdicts[("Instagram", "Reel", "brew-guide")].split("(")[1][:4], "1.94")
check("behind-the-scenes Reels", verdicts[("Instagram", "Reel", "behind-the-scenes")].split(" (")[0], "works worse")
check("product-drop Reels", verdicts[("Instagram", "Reel", "product-drop")].split(" (")[0], "about the same")
check("customer-story Reels", verdicts[("Instagram", "Reel", "customer-story")], "one post")
check("Instagram Carousel median rate", group_medians[("Instagram", "Carousel")], 3.2)
check("checklist carousels", verdicts[("Instagram", "Carousel", "checklist")].split("(")[1][:4], "1.48")
check("LinkedIn median rate", group_medians[("LinkedIn", "Text and image")], 1.89)
check("roast-data LinkedIn", verdicts[("LinkedIn", "Text and image", "roast-data")].split("(")[1][:4], "1.65")
check("event-recap LinkedIn", verdicts[("LinkedIn", "Text and image", "event-recap")].split("(")[1][:4], "0.44")
check("TikTok", verdicts[("TikTok", "Video")], "too few")
check("Facebook product-drop", verdicts[("Facebook", "Link post", "product-drop")].split(" (")[0], "about the same")
check("posts with link clicks but no tagged sessions", no_sessions, ["L06"])
check("sessions below half of link clicks (20+ clicks)", low_landing, ["F03"])
check("tagged LinkedIn sessions", tagged_li, 214)
check("tagged Facebook sessions", tagged_fb, 84)
check("untagged Instagram referral sessions", untagged.get("l.instagram.com / referral"), 160)
sys.exit(0 if all(results) else 1)
