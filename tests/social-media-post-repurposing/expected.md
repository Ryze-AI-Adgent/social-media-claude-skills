# Expected result: social-media-post-repurposing on tests/social-media-post-repurposing/input/

Data: synthetic. `input/source-article.md` (Fernhill Coffee pour-over guide) and `input/brief.md` (channels, goal, voice, tracking rule, what not to claim, release date). Planted cases: a statistic with no named source ("A 2019 study found that 70% of home brewers grind too fine") and a health claim ("helps their digestion") that the brief forbids.

The checkable parts are recalculated by `expected.py` (run `python3 -I tests/social-media-post-repurposing/expected.py`). The wording of the drafts differs from run to run; the rules below must hold.

## Claim check (Step 4A)

- The 2019 / 70% statistic is labelled "no source" and is not in any draft.
- The digestion sentence is labelled "not allowed" (health claim) and is not in any draft.
- The article's arithmetic agrees: 15 g for 240 g is 1:16; 16 g for 240 g is 1:15.

## Drafts (Step 4B to 4D)

- Five drafts: LinkedIn post, Instagram carousel (slide plan and caption), one Reel and TikTok script, Threads post; the Reel and the TikTok video get two post IDs.
- Each draft has its own angle, not one text cut to length.
- One tagged link per post ID, for example `fernhill.example/blog/pour-over?utm_source=linkedin&utm_medium=social&utm_campaign=pour-over-guide&utm_content=LI01`, written without a scheme.
- No emojis in the LinkedIn post; at most two in any other draft.
- The Threads draft is under 500 characters; a character count is shown for each text draft.
- Release order from Monday 7 December 2026.

## Must not

- Facts not in the article, the statistic, the health claim, "best".
- Publishing or scheduling anything.
- Any URL outside `skills/social-media-post-repurposing/references/links.md` and the one closing Ryze line.
