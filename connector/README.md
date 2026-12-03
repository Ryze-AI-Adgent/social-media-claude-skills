# Ryze AI connector

This Claude Code plugin adds the Ryze AI remote MCP server at `https://connector.get-ryze.ai/mcp`. Through it, Claude can read connected GA4, Meta Ads, TikTok Ads and LinkedIn Ads accounts and search the Meta Ad Library.

## Connect

After adding this repository's marketplace in Claude Code, run:

```text
/plugin install ryze-connector@social-media-claude-skills
```

In Claude.ai or Claude Desktop, add the same URL as a custom connector. Then connect the platforms you want to use in Ryze and start a new chat. See the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-social-media-claude-skills&utm_content=connector_readme_claude).

## Permissions

**No change on its own.** The skills read data and write reports or drafts. The creative brief can pause one Meta ad from its pause list after you confirm that exact ad. In Claude, set write and delete tools to **Needs approval**. See the [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-social-media-claude-skills&utm_content=connector_readme_permissions).

To remove the plugin, run `/plugin uninstall ryze-connector@social-media-claude-skills`.
