# Export guide: social media performance review

Menu names can change. If your screen differs, use the column names below.

## File 1. Post results (needed)

Use one row per post. You can use any source below. Combine channels in one table or attach a separate file for each channel.

| Channel | Where (menu names change) | Exposure | Typical goal action |
|---|---|---|---|
| Instagram | Meta Business Suite > Insights > Content, or Instagram professional dashboard > content you shared; export as CSV | Reach | Saves, shares |
| LinkedIn Page | Page admin view > Analytics > Posts (or Content) > Export | Impressions | Clicks |
| TikTok | TikTok Studio (or the TikTok analytics page) > Content > download data | Views | Profile views, shares |
| Facebook Page | Meta Business Suite > Insights > Content > Export | Reach | Link clicks |

Columns the skill uses (names differ; map them by meaning):

| Column | Why |
|---|---|
| Post ID or link | to name the post and match it with GA4 |
| Channel, format (Reel, carousel, text and image, video, link post) | the comparison groups |
| Date posted | the period |
| Content pattern (your own tag, for example "brew guide") | the verdicts; add it by hand or let the skill propose tags from the captions |
| Boosted (yes / no) | boosted posts are set aside |
| Age of the post when the numbers were taken, or the export date | posts of different ages are set aside |
| Exposure (reach, impressions or views) | the rate |
| Goal actions (saves, clicks, profile views) | the rate |
| Link clicks | the GA4 check |

Tip: collect a snapshot at the same age for each post, such as seven days after publication. If you have only one export, keep its date so Claude can group posts by age.

## File 2. GA4 sessions per post (optional)

For each post link, set `utm_content` to the post ID (see the GA4 URL builder page in `links.md`).

1. In GA4, open **Explore** > a free-form exploration.
2. Dimensions: **Session source / medium** and **Session manual ad content**. Metrics: **Sessions**, **Engaged sessions**, **Key events**.
3. Same dates as file 1. Filter source / medium to the social sources if the table is long.
4. Export as CSV (Share > Download file).

Rows with `(not set)` ad content are visits from untagged links, for example the Instagram link in bio (`l.instagram.com / referral`). They cannot be tied to one post.

## Sanity checks before the review

- Every row has a channel, a format and an exposure number.
- The goal action is the same inside each channel and format group.
- Boosted posts are marked; if not, ask.
- The sample data in this repository is synthetic (a made-up coffee shop) and its column names are modelled on the exports above. If a real export names a column differently, map it by meaning and say so once.
