---
name: hg-skill-authoring
description: Create and contribute skills to the HG claude-skills repository. Use when the user asks to create a new skill, add a skill to the HG repo, update an existing skill, or contribute to claude-skills. Covers workflow, PR process, and best practices.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# HG Skill Authoring

Create and contribute skills to the HG claude-skills repository following established patterns and best practices.

## Repository Structure

```
hg-claude-skills/
├── getting-started/        # This skill - install first
├── product/
│   ├── skills/            # Product team skills
│   └── subagents/         # Product team subagents
└── README.md
```

**Add your skills to appropriate directories** based on team or function. Product team uses `product/skills/`.

## Quick Start

**First time?** Copy this skill to your personal skills directory to have it available across all projects:

```bash
# From the repo root
cp -r getting-started ~/.claude/skills/
```

Or copy to a specific project:

```bash
# Copy to project skills directory
cp -r getting-started /path/to/your-project/.claude/skills/
```

Claude will automatically discover the skill when you start (or restart) Claude Code.

## Contribution Workflow

When creating or updating skills in this repository, follow this exact process:

### 1. Create skill in your local .claude directory first

```bash
# Work in your personal skills directory
~/.claude/skills/your-skill-name/
```

Develop and test the skill locally before adding to repo.

### 2. Copy to HG repo when ready

```bash
# Copy to appropriate location
cp -r ~/.claude/skills/your-skill-name /path/to/hg-claude-skills/product/skills/
```

### 3. Create feature branch (required)

**Important**: Direct pushes to `main` are blocked. Always use branches and PRs.

```bash
cd /path/to/hg-claude-skills
git checkout -b add-your-skill-name
git add product/skills/your-skill-name
```

**Branch naming**: Use descriptive names like `add-clickhouse-skill` or `update-jira-skill`.

### 4. Commit with descriptive message

Follow existing commit message style. See [reference/commit-guide.md](reference/commit-guide.md).

```bash
git commit -m "$(cat <<'EOF'
Add [skill name] skill with [key features]

Brief description of what the skill does and why it's useful.

Key features:
- Feature 1
- Feature 2
- Feature 3

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
EOF
)"
```

### 5. Push branch and create PR

```bash
git push -u origin add-your-skill-name
gh pr create --title "Add [skill name]" --body "[description]"
```

### 6. Merge PR

```bash
gh pr merge [PR-NUMBER] --squash --delete-branch
```

### 7. Sync local main

```bash
git checkout main
git reset --hard origin/main
```

## Skill Structure Best Practices

Follow Anthropic's best practices. See [reference/best-practices.md](reference/best-practices.md) for complete guide.

**Key principles**:
- **Concise is key**: Only include what Claude doesn't already know
- **Progressive disclosure**: Use SKILL.md as table of contents, details in reference files
- **Third person descriptions**: "Processes Excel files" not "I can help you process Excel files"
- **Clear triggers**: Include when to use the skill in description

**Example structure**:

```
your-skill-name/
├── SKILL.md              # Main file with overview (< 500 lines)
└── reference/
    ├── guide.md          # Detailed instructions
    ├── examples.md       # Usage examples
    └── api-reference.md  # API/schema details
```

## Testing Before Submission

**Test your skill** with Claude before submitting:

1. Copy to personal skills: `cp -r your-skill-name ~/.claude/skills/`
2. Restart Claude Code to load the skill
3. Verify trigger: Ask questions that should activate the skill
4. Check references: Ensure Claude can navigate to reference files
5. Test examples: Verify code examples work as expected

## Repository Rules

**Must follow**:
- ✅ All changes via pull requests (direct push blocked)
- ✅ Use feature branches with descriptive names
- ✅ Follow existing commit message style
- ✅ Test skills locally before submitting
- ✅ Include Co-Authored-By: Claude if using Claude Code

## Common Tasks

### Update existing skill

```bash
cd /path/to/hg-claude-skills
git checkout -b update-skill-name
# Make your edits
git add product/skills/skill-name
git commit -m "Update [skill-name]: [description]"
git push -u origin update-skill-name
gh pr create
```

### Add reference documentation

```bash
# Add new reference file
touch product/skills/skill-name/reference/new-guide.md
# Link from SKILL.md
echo "See [reference/new-guide.md](reference/new-guide.md)" >> SKILL.md
```

## Need Help?

- **Skill best practices**: See [reference/best-practices.md](reference/best-practices.md)
- **Commit message guide**: See [reference/commit-guide.md](reference/commit-guide.md)
- **Example skills**: Browse `product/skills/` for working examples
- **Official docs**: https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview
