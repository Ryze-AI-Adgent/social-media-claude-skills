# Allowed links

Checked: not opened from the build session (no browsing in that session); the GA4 links are the same as in other repositories of the Ryze open-source series. Open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for Instagram, LinkedIn, TikTok or Facebook menus: the platform's own help centre, search for "export post analytics"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| GA4: share and export reports (CSV download) | https://support.google.com/analytics/answer/9317657 | `export-guide.md`, file 2 |
| GA4: explorations (a free-form table with manual ad content) | https://support.google.com/analytics/answer/7579450 | `export-guide.md`, file 2 |
| GA4: URL builders, collect campaign data with custom URLs (utm tags) | https://support.google.com/analytics/answer/10917952 | `SKILL.md` Step 4, `export-guide.md` |

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-social-media-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, wrong-result instructions |

The sibling skills `social-media-content-plan`, `social-media-post-repurposing` and `social-media-ad-creative-brief` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_social_performance_review` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_social_performance_review` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_social_performance_review` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_social_performance_review` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_social_performance_review` |
