# Recorded answer: social-media-performance-review

Codex export run, 1 December 2026. The [prompt](../tests/social-media-performance-review/prompt.md) and [posts-60d.csv](../tests/social-media-performance-review/input/posts-60d.csv), [ga4-sessions-by-post.csv](../tests/social-media-performance-review/input/ga4-sessions-by-post.csv) describe a fictional coffee shop.

---

## Verdict

Of 30 posts, 27 are comparable. Brew-guide Reels, Instagram checklists and LinkedIn roast-data posts led their groups. Behind-the-scenes Reels and LinkedIn event recaps trailed. Four TikTok videos are too few for a verdict. Check the link on F03 first. It recorded 9 tagged sessions from 35 clicks.

## Posts set aside

| Post | Why |
|---|---|
| R08 | Boosted |
| L07 | Measured at 30 days. Other LinkedIn posts were measured at 7 days. |
| R09 | Reached 240 people, below the Reel cut-off of 1,000 (25% of 4,000). |

## Patterns by channel

Rate = goal actions ÷ exposure × 100. The index is the pattern's mean rate divided by the group median. Two posts give an early signal.

| Group and rate | Pattern | Posts | Mean rate | Group median | Index | Verdict |
|---|---|---:|---:|---:|---:|---|
| Instagram Reel, saves per 100 reached | Brew guide | 2 | 4.25% | 2.19% | 1.94× | Works better |
| Instagram Reel | Product drop | 2 | 2.20% | 2.19% | 1.00× | About the same |
| Instagram Reel | Behind the scenes | 2 | 1.00% | 2.19% | 0.46× | Works worse |
| Instagram Reel | Customer story | 1 | 2.19% | 2.19% | - | Idea to test |
| Instagram carousel, saves per 100 reached | Checklist | 2 | 4.75% | 3.20% | 1.48× | Works better |
| Instagram carousel | Origin story | 1 | 2.50% | 3.20% | - | Idea to test |
| Instagram carousel | Product drop | 1 | 2.20% | 3.20% | - | Idea to test |
| Instagram carousel | Recipe | 1 | 3.20% | 3.20% | - | Idea to test |
| LinkedIn, clicks per 100 impressions | Roast data | 2 | 3.11% | 1.89% | 1.65× | Works better |
| LinkedIn | Origin story | 2 | 1.89% | 1.89% | 1.00× | About the same |
| LinkedIn | Event recap | 2 | 0.83% | 1.89% | 0.44× | Works worse |
| Facebook link post, clicks per 100 reached | Product drop | 2 | 2.09% | 2.00% | 1.05× | About the same |
| Facebook link post | Recipe | 2 | 2.04% | 2.00% | 1.02× | About the same |
| Facebook link post | Event recap | 1 | 1.50% | 2.00% | - | Idea to test |

TikTok profile views per 100 video views: T01 1.00%, T02 0.90%, T03 0.95%, T04 1.05%. The group has four posts, so there is no pattern verdict.

## Tagged visits

| Post | Link clicks | GA4 sessions | Key events | Sessions per click |
|---|---:|---:|---:|---:|
| L01 | 14 | 6 | 0 | 43% |
| L02 | 63 | 41 | 3 | 65% |
| L03 | 30 | 18 | 1 | 60% |
| L04 | 61 | 44 | 4 | 72% |
| L05 | 15 | 7 | 0 | 47% |
| L06 | 38 | - | - | No tagged visits found |
| L07 | 170 | 98 | 5 | 58% |
| F01 | 30 | 22 | 2 | 73% |
| F02 | 26 | 19 | 1 | 73% |
| F03 | 35 | 9 | 0 | 26% |
| F04 | 18 | 13 | 0 | 72% |
| F05 | 29 | 21 | 1 | 72% |

Tagged totals were 214 LinkedIn sessions and 84 Facebook sessions. Untagged traffic included 160 sessions from `l.instagram.com / referral` and 25 from `linkedin.com / referral`. L07 is included in the visit check because it has a tag. Its age rules it out of the pattern comparison.

## What to do next

1. Open the published links on F03 and L06. Check that the tag survives redirects and that GA4 runs on the destination page. Platform clicks and GA4 sessions count different things.
2. Replace one behind-the-scenes Reel with a brew guide. Try another Instagram checklist and record its saves at 7 days.
3. Swap a LinkedIn event recap for a roast-data post once you have figures you can share.
4. Collect at least one more TikTok video at the same age before comparing patterns.

The files do not show where visit tracking failed. Check tagged sessions again with a fresh GA4 export after testing the links.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-social-media-claude-skills&utm_content=skill_offer_repeat_social_performance_review), I can pull the tagged GA4 sessions again after you check F03 and L06.
