# Input guide: social media post repurposing

Menu names can change. If your screen differs, use the column names below.

## Input 0. The source (needed)

- The full text of the article, or the transcript of the video, pasted or attached.
- The page where it lives (for the link), for example `example.com/blog/post`.
- Keep any sources the article names (studies, data) in the text: a number with a named source can be used, a number without one is left out.

## Input 1. The brief (needed; defaults if missing)

| Item | Example |
|---|---|
| Channels and formats | LinkedIn page, Instagram carousel, Reel and TikTok (one script), Threads |
| Goal | visits to the article; second goal: saves |
| Voice | friendly, short sentences, no jargon; emoji rule per channel |
| Tracking rule | `utm_source` = platform, `utm_medium` = social, `utm_campaign` = short name, `utm_content` = post ID |
| What not to claim | health benefits, "best", anything not in the source |
| Release date | posts start on Monday |

## Character limits (at the time of writing; check before posting)

| Where | Limit |
|---|---|
| LinkedIn post | 3,000 characters |
| Instagram caption | 2,200 characters |
| Threads post | 500 characters |

For Reel and TikTok scripts, give each scene a duration and count the spoken text. Use the link in bio or a story link sticker for clickable links on Instagram.

## Input 2. GA4 results of earlier tagged posts (optional)

1. In GA4, open **Explore** > a free-form exploration.
2. Dimensions: **Session source / medium**, **Session campaign** and **Session manual ad content**. Metrics: **Sessions**, **Engaged sessions**, **Key events**.
3. Filter the campaign to the one you want, set the dates from the release day.
4. Export as CSV.

## Sanity checks before writing

- The source is the final, published version.
- The page in the link is the page where the source lives.
- The brief's "do not claim" list is written out, not "the usual".
- The sample article in this repository is synthetic (a made-up coffee shop) and contains two planted claims that must be left out.
