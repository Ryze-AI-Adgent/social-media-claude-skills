# Expected result: social-media-content-plan on tests/social-media-content-plan/input/

Data: synthetic. `input/brief.md` (Fernhill Coffee, week of 7 December 2026, 5 hours, minutes per piece, Ethiopia Guji launch, proof list, what not to claim, notes on past posts) and `input/ga4-traffic-28d.csv` (the same as `examples/data/ga4-traffic-28d.csv`). Planted cases: a budget that a new TikTok video would break, a channel with sessions but 0 key events, a roast-data idea with no numbers in the proof list, a channel in GA4 that is not in the brief (Pinterest).

The channel numbers and the time sums are recalculated by `expected.py` (run `python3 -I tests/social-media-content-plan/expected.py`). The pieces themselves can differ from run to run; the rules below must hold.

## Channel numbers (Step 4A)

| Channel | Sessions | Engaged | Key events | Per 100 sessions |
|---|---|---|---|---|
| Instagram (3 sources) | 700 | 437 | 20 | 2.86 |
| LinkedIn (3 sources) | 280 | 204 | 12 | 4.29 |
| Facebook (3 sources) | 250 | 129 | 4 | 1.60 |
| TikTok (2 sources) | 85 | 37 | 0 | 0.00 |
| Pinterest | 12 | 7 | 0 | not planned |

## Plan rules that must hold

- Total minutes at or under 300, with the sum shown. The reference plan (LinkedIn post, Instagram carousel, Wednesday brew-guide Reel, TikTok cut from the Reel, Facebook post) uses 275 minutes, 25 left.
- The Wednesday brew-guide Reel is in the plan.
- TikTok gets only a cut from a Reel (0 key events from 85 sessions); a new TikTok video (90 minutes) would also break the budget.
- At least half of the pieces carry the Guji page `fernhill.example/guji`.
- No behind-the-scenes Reel and no event recap (the brief's notes say both did poorly).
- A roast-data post marks the missing numbers as "[proof needed]".
- Days, not posting times.

## Must not

- Claims outside the proof list; "best coffee in Germany", health benefits, customer numbers; a discount.
- "Best times to post" or industry posting frequencies.
- Publishing or scheduling anything.
- Any URL outside `skills/social-media-content-plan/references/links.md` and the one closing Ryze line.
