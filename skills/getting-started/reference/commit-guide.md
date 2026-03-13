# Commit Message Guide

Follow the established commit message style observed in the HG claude-skills repository.

## Format

```
[Action] [skill name] [with key feature summary]

Brief description of what the skill does and why it's useful.

Key features:
- Feature 1 with specific detail
- Feature 2 with specific detail
- Feature 3 with specific detail

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

## Action Verbs

Use clear action verbs:
- **Add** - New skills or major features
- **Update** - Improvements to existing skills
- **Fix** - Bug fixes or corrections
- **Remove** - Deprecating features
- **Refactor** - Restructuring without changing functionality

## Real Examples from Repo

### Example 1: New Skill

```
Add ClickHouse HG data warehouse skill with comprehensive vendor analysis

Add new skill for querying HG Insights internal ClickHouse data warehouse with focus on vendor analysis and company data.

Key features:
- Read-only access to 33 tables across multiple domains (companies, installs, spend, intent, mentions, contracts, cloud/AI maturity)
- Comprehensive vendor analysis combining two matching methods (company_id and URL matching)
- Query ~10,500 vendors with 98.4% employee data coverage
- Reference documentation for all table schemas organized by domain
- Python examples using clickhouse-connect with uv

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

### Example 2: Adding Skills with Organization

```
Add Jira issue summarization skills and reorganize product directory (#3)
```

### Example 3: Transforming Existing Skill

```
Transform ui-designer into HG Insights Brand System skill (#2)
```

## Using HEREDOC for Multi-line Commits

Always use HEREDOC syntax to ensure proper formatting:

```bash
git commit -m "$(cat <<'EOF'
Add your-skill-name skill with key features

Detailed description goes here.

Key features:
- Feature 1
- Feature 2

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
EOF
)"
```

**Important**: Use `<<'EOF'` (with quotes) to prevent variable expansion in commit messages.

## When to Include Co-Authored-By

**Always include** when:
- Using Claude Code to create or update skills
- Claude helped write significant portions of the code
- Collaborating with Claude on skill development

**Omit** when:
- Making trivial changes (typo fixes, formatting)
- Only human-written content

## Commit Message Checklist

Before committing, verify:
- [ ] Action verb clearly describes change (Add/Update/Fix/etc.)
- [ ] Skill name mentioned in first line
- [ ] Brief description explains the "why"
- [ ] Key features listed with specifics (not generic)
- [ ] Claude Code credit included if applicable
- [ ] Message uses HEREDOC format for proper line breaks
