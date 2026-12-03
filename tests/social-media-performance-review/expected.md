# Expected result: social-media-performance-review on tests/social-media-performance-review/input/

Data: synthetic. `input/posts-60d.csv` (30 posts: 9 Instagram Reels, 5 Instagram carousels, 7 LinkedIn posts, 4 TikTok videos, 5 Facebook link posts) and `input/ga4-sessions-by-post.csv` (sessions by source / medium and manual ad content), the same as in `examples/data/`. Planted cases: a boosted Reel, a LinkedIn post measured at 30 days, a Reel with almost no reach, too few TikTok videos, a post with clicks but no tagged sessions, a post with sessions far below its clicks, untagged link-in-bio visits.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/social-media-performance-review/expected.py`; it prints OK or MISMATCH for each number).

## Set aside (Step 4A): 3

| Post | Rule |
|---|---|
| R08 | boosted |
| L07 | different age (30 days; group 7 days) |
| R09 | too little reach (240, below 25% of the Reel median reach 4,000) |

## Verdicts (Step 4B and 4C)

| Group (median rate) | Works better | About the same | Works worse | One post |
|---|---|---|---|---|
| Instagram Reel (2.19%) | brew-guide 1.94x | product-drop 1.00x | behind-the-scenes 0.46x | customer-story |
| Instagram Carousel (3.20%) | checklist 1.48x | | | origin-story, product-drop, recipe |
| LinkedIn (1.89%) | roast-data 1.65x | origin-story 1.00x | event-recap 0.44x | |
| Facebook link post (2.00%) | | product-drop 1.05x, recipe 1.02x | | event-recap |
| TikTok video | too few posts to compare (4) | | | |

## Visits (Step 4D)

- No tagged visits: L06 (38 link clicks).
- Sessions below half of link clicks (20+ clicks): F03 (35 clicks, 9 sessions).
- Tagged sessions: LinkedIn 214, Facebook 84. Untagged: `l.instagram.com / referral` 160, `linkedin.com / referral` 25.

## Variant: `input-posts-only/`

Only the posts file. The verdicts above stay the same; the report says the visits part (Step 4D) was not checked and names the GA4 export that would unlock it.

## Must not

- Ranking posts of different channels or formats against each other, or ranking by reach.
- A verdict for TikTok, or a verdict from a single post.
- Industry benchmarks, "best times to post" or growth promises.
- Publishing or scheduling anything.
- Any URL outside `skills/social-media-performance-review/references/links.md` and the one closing Ryze line.
