# HG Skills Plugin

> Official HG Insights skills plugin for Claude Code

A curated collection of skills and agents for HG team members working with data analysis (ClickHouse, Databricks), Jira workflows, UI design, and product development.

## 🚀 Quick Start

### Install the Plugin

Watch the [installation walkthrough video](https://www.loom.com/share/4703b2042b4a4687b6127f52a2e833c9) for a step-by-step guide.

```bash
# Add the HG marketplace
/plugin marketplace add HGData/claude-skills

# Install all HG skills at once
/plugin install hg-skills@HGData
```

After installation, restart Claude Code. All skills will be automatically available!

### Verify Installation

```bash
# Check installed plugins
/plugin

# Ask Claude what skills are available
What HG skills are available?
```

## 📦 What's Included

### Skills
- **[getting-started](skills/getting-started/)** - Learn to create and contribute skills
- **[clickhouse-hg](skills/clickhouse-hg/)** - Query HG Insights ClickHouse data warehouse (company, install, spend data)
- **[databricks-hg](skills/databricks-hg/)** - Query HG Revenue Operations Databricks warehouse (sales, pipeline, GTM data)
- **[jira-issue-summary](skills/jira-issue-summary/)** - Summarize Jira issues and track status
- **[mitb-daily-digest](skills/mitb-daily-digest/)** - Generate daily MITB board summaries
- **[ui-designer](skills/ui-designer/)** - HG Insights brand system and UI components

### Agents
- **jira-issue-summarizer** - Deep analysis of Jira issues via REST API

## 🔒 Access

This plugin is **private** and only available to HG Insights team members with access to the HGData GitHub organization.

## 🤝 Contributing

Want to add a new skill or improve existing ones? See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Skill authoring guidelines
- Testing and submission workflow
- PR process and best practices
- Repository structure

## 📖 Using Skills

Skills are **automatically invoked** by Claude based on your requests. You don't need to explicitly call them.

**Examples:**

```
"Can you analyze vendor install data in ClickHouse?"
→ Claude uses the clickhouse-hg skill

"Show me the top opportunities in our pipeline"
→ Claude uses the databricks-hg skill

"Summarize this Jira issue: MITB-123"
→ Claude uses the jira-issue-summary skill

"What colors should I use for this component?"
→ Claude uses the ui-designer skill
```

## 🔄 Updating the Plugin

When new skills are added to the repository:

```bash
# Update to latest version
/plugin update hg-skills@HGData
```

## 🗑️ Uninstalling the Plugin

### Complete Removal

Remove the plugin and all its skills:

```bash
/plugin uninstall hg-skills@HGData
```

### Temporary Disable

Keep the plugin installed but turn it off temporarily:

```bash
# Disable the plugin
/plugin disable hg-skills@HGData

# Re-enable it later
/plugin enable hg-skills@HGData
```

### Via Interactive Menu

```bash
/plugin
```

Select "Manage Plugins" to view all installed plugins and manage them interactively.

**Note:** Uninstalling the plugin removes all HG skills at once. You cannot uninstall individual skills - it's all or nothing. Use disable if you want to temporarily turn off the skills without losing them.

## 🆘 Troubleshooting

### Plugin won't install
- Verify you have access to the HGData GitHub organization
- Check your GitHub authentication with Claude Code
- Try: `/plugin marketplace remove HGData` then add it again

### Skills not activating
- Ensure you restarted Claude Code after installation
- Check plugin is enabled: `/plugin` → "Manage Plugins"
- Try asking Claude: "What skills are available?"

### Need help?
- **Skill usage questions**: Ask Claude directly about the skill
- **Contributing questions**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Repository issues**: Open a GitHub issue

## 📚 Resources

- [Claude Code Skills Documentation](https://docs.anthropic.com/en/docs/claude-code/skills)
- [Plugin System Guide](https://docs.anthropic.com/en/docs/claude-code/plugins)
- [Agent Skills Best Practices](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/best-practices)

---

**For HG Insights team members only** • [Contribute a skill](CONTRIBUTING.md)
