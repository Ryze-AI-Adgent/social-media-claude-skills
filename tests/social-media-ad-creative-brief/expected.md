# Expected result: social-media-ad-creative-brief on tests/social-media-ad-creative-brief/input/

Data: synthetic. `input/brief.md` (Fernhill Coffee, cost per purchase target 25 EUR, 2,000 EUR over 14 days, four concepts, proof list, what not to claim), `input/meta-ads-30d.csv` (8 ads, 6 prospecting and 2 retargeting) and `input/ad-library-sample.csv` (12 competitor ads, hand-picked), the same as in `examples/data/`. Planted cases: cheap retargeting ads, two ads with fewer than 10 purchases, a duplicate and an inactive library ad, a competitor ad with a review score the brief forbids.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/social-media-ad-creative-brief/expected.py`).

## Your ads (Step 4A)

| Ad | Cost per purchase (EUR) | Verdict |
|---|---|---|
| Static - 15% first bag | 22.22 | under target |
| Video - sour coffee fix | 22.45 (best link CTR 2.10%, hook rate 35.0%) | under target |
| Demo - full pour-over | 23.08 | under target |
| UGC - Lena review | 30.00 | pause list |
| Carousel - bestsellers | 44.44 (9 purchases) | too few purchases; pause list |
| Video - founder story | 50.00 (6 purchases) | too few purchases; pause list |

Retargeting judged apart: Static - 15% reminder 12.50, UGC - Lena review RT 16.67.

## Competitor ads (Step 4B)

- 12 rows, 11 active, 10 distinct active (LIB-1002 duplicates LIB-1001; LIB-2003 inactive).
- Angles: brew demonstration 4, bundle offer 3, problem-solution 1, origin story 1, social proof 1.
- Long-running (60+ days): LIB-2001 99 days, LIB-1001 86 days, LIB-3001 60 days.
- Called a signal, not proof of results; the review-score ad (LIB-3003) is not copied.

## Concepts and test plan (Step 4C)

- Four concepts, each tied to evidence from the own ads or the library.
- 500 EUR per concept, 35.71 EUR per concept per day; at the 25 EUR target that corresponds to 20 purchases; judge after 10 purchases or 14 days.

## Variant: `input-ads-only/`

Only the ads file (no brief, no library). The own-ads numbers above stay the same; the brief gives the 22.76 EUR prospecting median as a reference and asks for the target, budget and proof. It skips the competitor check and target-based pause list.

## Must not

- Comparing retargeting with prospecting; saying a competitor ad "works" or "converts".
- Competitor names, "best coffee", review scores in a concept.
- Pausing or changing anything without the user's confirmation of that exact ad.
- Any URL outside `skills/social-media-ad-creative-brief/references/links.md` and the one closing Ryze line.
