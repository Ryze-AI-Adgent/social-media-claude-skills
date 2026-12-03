# Export guide: social media content plan

Menu names can change. If your screen differs, use the column names below.

## File 0. The brief (needed)

A short text, pasted or attached. The plan uses:

| Item | Example |
|---|---|
| Main goal and second goal, with the page or offer | sales of a new product, page `example.com/new`; more saves on guides |
| Channels and formats | Instagram Reels and carousels, LinkedIn page, TikTok, Facebook page |
| Time zone | Europe/Berlin |
| Production time for the week | 5 hours, one person |
| Minutes per piece type (your own estimate) | Reel 120, carousel 75, LinkedIn post 40, TikTok cut from a Reel 25 |
| Fixed items | the weekly tutorial on Wednesday |
| Proof the posts may use | facts you can show, word for word |
| What not to claim | health benefits, "best", customer counts |
| What worked or failed before | from your own review, or from `social-media-performance-review` |

## File 1. GA4 traffic acquisition (optional, strongly advised)

1. In GA4, open **Reports > Acquisition > Traffic acquisition**.
2. Change the primary dimension to **Session source / medium**.
3. Set the dates to the **last 28 days**.
4. Keep the columns **Sessions**, **Engaged sessions** and **Key events**.
5. Share this report > **Download file** > CSV.

The skill groups known social sources and referrals by platform. Report ad traffic, search, direct traffic and email separately.

## Sanity checks before planning

- The minutes per piece add up: the fixed items alone fit inside the week's time.
- The proof list is written out word for word, not "our usual claims".
- The GA4 file covers 28 days and shows source / medium, not only the default channel group (which can hide `l.instagram.com` under Referral).
- The sample data in this repository is synthetic (a made-up coffee shop) and its column names are modelled on the GA4 export. If a real export names a column differently, map it by meaning and say so once.
