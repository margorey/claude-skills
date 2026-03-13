# Contributing to HG Skills

> Guide for creating and contributing skills to the HG Skills plugin

Thank you for contributing to the HG Skills plugin! This guide will help you create high-quality skills that benefit the entire HG team.

## 🚀 Quick Start

**First time contributing?** Copy the getting-started skill to learn the workflow:

```bash
# From the repo root
cp -r skills/getting-started ~/.claude/skills/

# Restart Claude Code to load the skill
```

The getting-started skill provides comprehensive guidance on skill authoring, PR workflow, and best practices.

## 📁 Repository Structure

```
hg-claude-skills/
├── .claude-plugin/
│   ├── plugin.json           # Plugin metadata
│   └── marketplace.json      # Marketplace configuration
├── skills/                   # All skills go here
│   ├── getting-started/      # Contribution guide
│   ├── clickhouse-hg/
│   ├── jira-issue-summary/
│   └── ...
├── agents/                   # Subagents (optional)
│   └── jira-issue-summarizer.md
├── README.md                 # Plugin documentation
└── CONTRIBUTING.md          # This file
```

## 🔄 Contribution Workflow

### 1. Create skill locally first

Work in your personal skills directory to develop and test:

```bash
# Create your skill
mkdir -p ~/.claude/skills/your-skill-name
cd ~/.claude/skills/your-skill-name

# Create SKILL.md with frontmatter
cat > SKILL.md << 'EOF'
---
name: your-skill-name
description: What it does and when to use it
---

# Your Skill Name

## Instructions
[Your skill content here]
EOF
```

### 2. Test thoroughly

Before submitting, test your skill extensively:

1. Restart Claude Code to load the skill
2. Ask questions that should trigger the skill
3. Verify all examples work correctly
4. Check that reference files are accessible
5. Test edge cases and error scenarios

### 3. Copy to repository

When ready, copy your tested skill to the plugin repo:

```bash
# Copy to the repo
cp -r ~/.claude/skills/your-skill-name /path/to/hg-claude-skills/skills/

# Navigate to repo
cd /path/to/hg-claude-skills
```

### 4. Create feature branch

**Important**: Direct pushes to `main` are blocked. Always use branches:

```bash
git checkout -b add-your-skill-name
git add skills/your-skill-name
```

**Branch naming conventions:**
- `add-skill-name` - New skills
- `update-skill-name` - Improvements to existing skills
- `fix-skill-name` - Bug fixes

### 5. Commit with descriptive message

Follow the established commit message format:

```bash
git commit -m "$(cat <<'EOF'
Add [skill-name] skill with [key features]

Brief description of what the skill does and why it's useful.

Key features:
- Feature 1 with specific detail
- Feature 2 with specific detail
- Feature 3 with specific detail

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
EOF
)"
```

See [skills/getting-started/reference/commit-guide.md](skills/getting-started/reference/commit-guide.md) for examples.

### 6. Push and create PR

```bash
git push -u origin add-your-skill-name

# Create PR using GitHub CLI
gh pr create --title "Add [skill name]" --body "$(cat <<'EOF'
## Summary
Brief description of the skill and its purpose

## What's included
- Feature 1
- Feature 2

## Testing
- [ ] Tested locally with multiple scenarios
- [ ] Verified all examples work
- [ ] Checked reference files are accessible

🤖 Generated with [Claude Code](https://claude.com/claude-code)
EOF
)"
```

### 7. Get it reviewed and merged

Once approved:

```bash
gh pr merge [PR-NUMBER] --squash --delete-branch
```

Then sync your local main:

```bash
git checkout main
git pull origin main
```

## ✅ Skill Best Practices

### Frontmatter Requirements

```yaml
---
name: skill-name                # lowercase, numbers, hyphens only (max 64 chars)
description: What it does and when to use it  # Include both! (max 1024 chars)
allowed-tools: Read, Bash       # Optional: restrict tools
---
```

### Description Guidelines

Include **both** what the skill does AND when to use it:

**Good:**
```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**Bad:**
```yaml
description: Helps with documents
```

### Content Guidelines

1. **Concise is key** - Only include what Claude doesn't already know
2. **Third person** - "Processes files" not "I can help you process files"
3. **Keep SKILL.md under 500 lines** - Use progressive disclosure with reference files
4. **Use concrete examples** - Show, don't tell
5. **Consistent terminology** - Pick one term and stick with it

### Structure Pattern

```
your-skill-name/
├── SKILL.md              # Main file (< 500 lines)
└── reference/            # Details loaded as needed
    ├── guide.md          # Detailed instructions
    ├── examples.md       # Usage examples
    └── api-reference.md  # API/schema details
```

### Progressive Disclosure

Link to reference files for details:

```markdown
## Quick start
[Basic example here]

## Advanced usage
See [reference/advanced-guide.md](reference/advanced-guide.md)

## API Reference
See [reference/api.md](reference/api.md)
```

## 🚫 Common Mistakes to Avoid

- ❌ Using Windows-style paths (`reference\guide.md`)
- ❌ Offering too many options ("You can use X, or Y, or Z...")
- ❌ Including time-sensitive information
- ❌ Mixing terminology throughout the skill
- ❌ Nesting references too deep
- ❌ Writing in first or second person
- ❌ Including explanations Claude already knows

## 📋 Pre-submission Checklist

Before creating your PR:

- [ ] Description includes what skill does AND when to use it
- [ ] SKILL.md body is under 500 lines
- [ ] All file references are one level deep
- [ ] Consistent terminology throughout
- [ ] Examples are concrete, not abstract
- [ ] No time-sensitive information
- [ ] All paths use forward slashes
- [ ] Tested with multiple real-world scenarios
- [ ] Reference files have clear purposes
- [ ] Third-person writing throughout

## 🔍 Testing Checklist

Test your skill thoroughly:

- [ ] Skill activates on relevant queries
- [ ] Examples work as documented
- [ ] Reference files are accessible
- [ ] Edge cases are handled
- [ ] Error scenarios work correctly
- [ ] Tools restrictions work (if using allowed-tools)
- [ ] No conflicts with existing skills

## 📚 Additional Resources

- [skills/getting-started/SKILL.md](skills/getting-started/SKILL.md) - Complete authoring guide
- [skills/getting-started/reference/best-practices.md](skills/getting-started/reference/best-practices.md) - Detailed best practices
- [skills/getting-started/reference/commit-guide.md](skills/getting-started/reference/commit-guide.md) - Commit message examples
- [Official Skills Documentation](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)
- [Skills Best Practices](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/best-practices)

## 🆘 Need Help?

- **Skill authoring questions**: Copy the `getting-started` skill for comprehensive guidance
- **Example skills**: Browse existing skills in `skills/` directory
- **Technical issues**: Open a GitHub issue
- **Quick questions**: Ask in the HG team chat

## 🎯 Skill Ideas

Looking for inspiration? Consider creating skills for:

- Data analysis workflows
- API integrations
- Testing automation
- Documentation generation
- Code review processes
- Team-specific conventions
- Tool-specific guides

---

**Ready to contribute?** Start by copying and reviewing the `getting-started` skill!
