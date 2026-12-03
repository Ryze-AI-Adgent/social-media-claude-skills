<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-social-media-claude-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Social media Claude skills</h1>

<p align="center">Use source material and a channel brief to draft organic posts, build content plans and report on post performance.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-social-media-claude-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Social media Claude skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Draft a content plan or turn source material into social posts | ✅ | ✅ |
| Review supplied performance reports and group exported comments for follow-up | ✅ | ✅ |
| Pull available GA4 sessions or key events for tagged links in chat | ❌ | ✅ |
| Read available ad account performance for boosted posts without a separate export | ❌ | ✅ |

These skills plan posts and review the social content and links you provide without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling connected analytics alongside your content review.

## Quick start

Draft five posts for the fictional Fernhill Coffee using approved article excerpts. The JSON brief sets the format, tracking IDs and character limits. The local check counts text without counting separate links and checks the excerpts against the source.

```sh
python skills/social-media-post-repurposing/draft_posts.py tests/social-media-post-repurposing/input/source-article.md examples/data/repurpose-brief.json
```

The example creates five drafts: a LinkedIn post, an Instagram carousel, an Instagram Reel, a TikTok video and a Threads post. The LinkedIn draft uses 105 of 450 characters, and the carousel uses 215 of 240. The Reel and TikTok use the same video outline with separate tracking IDs.

## Install in Claude Code

Copy the extracted skill folders into the project where you want to use Claude. In PowerShell, run these commands from the repository root. Replace the example path with your project path:

```powershell
$project = '/path/to/your-project'
New-Item -ItemType Directory -Force "$project/.claude/skills" | Out-Null
Copy-Item -Path './skills/*' -Destination "$project/.claude/skills" -Recurse
Set-Location $project
claude
```

Open `/social-media-post-repurposing` and provide the relevant input files or paths. Each ZIP extracts to a single skill folder. Copy that folder into the same project directory. Before sharing files, remove secrets and customer identifiers. Claude Code runs local tools in the project and may send prompts and tool context to your configured model service. The standalone Python example reads local files without calling a model. [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

## Five skills

- [social-media-ad-creative-brief](skills/social-media-ad-creative-brief/SKILL.md) · Turn existing creative evidence into a campaign test brief.
- [social-media-comment-triage](skills/social-media-comment-triage/SKILL.md) · Group organic comments, set review priorities and draft replies.
- [social-media-content-plan](skills/social-media-content-plan/SKILL.md) · Allocate a weekly editorial calendar within realistic capacity.
- [social-media-performance-review](skills/social-media-performance-review/SKILL.md) · Find organic post patterns in platform exports.
- [social-media-post-repurposing](skills/social-media-post-repurposing/SKILL.md) · Create channel-specific drafts with checked claims and tracking.

## Optional hosted access

Provide the source and your channel brief. Optional [Ryze](https://www.get-ryze.ai/) access can add GA4 results for tagged links or ad context for the creative brief. You may still need exports for organic platform metrics. The skills prepare drafts for review. Your team handles publishing, scheduling and replies. The [Ryze connector setup](connector/README.md) is separate from the local Python check. Before you authorize a connection, review its account permissions, terms and data handling. Live data tools require an active [Ryze](https://www.get-ryze.ai/) plan or trial. Review the current [trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-social-media-claude-skills&utm_content=readme_access_terms).

In Claude.ai or Claude Desktop, enable code execution if available and open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill. The hosted service receives any files you attach, subject to your workspace settings. [Anthropic's custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

[Google Analytics campaign URL parameters](https://support.google.com/analytics/answer/10917952) · [Sample inputs and reports](examples/README.md) · [License](LICENSE) · [Attribution and trademarks](NOTICE)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Technical SEO Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills): Claude skills to audit crawl findings, indexing, internal links and Product schema with local examples.
- [Ryze AI - HTML email campaign preview for Claude Code](https://github.com/irinabuht12-oss/ryze-email-campaigns-claude): Claude Code skill and offline CLI that turn a product brief and PNG into HTML and plain-text campaign email previews.
- [Ryze AI - Claude Skills for Marketing: 49 free marketing skills for Claude Code and claude.ai](https://github.com/irinabuht12-oss/ryze-claude-marketing-skills): Marketing skills for Claude Code and Claude.ai covering paid ads, SEO, landing pages, email, and analytics, with optional live data via [Ryze AI](https://www.get-ryze.ai/) MCP.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
