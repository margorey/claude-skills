# Jira Issue Summary Skill

A Claude Code skill that fetches comprehensive Jira issue details (title, description, and all comments) from Jira Cloud URLs.

## Features

- Extracts issue title, description, and all comments
- Converts Atlassian Document Format (ADF) to readable markdown
- Shows metadata: status, priority, assignee, reporter, timestamps
- Works with any Jira Cloud instance (*.atlassian.net)

## Setup

### 1. Create a Jira API Token

1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Click **"Create API token"**
3. Give it a name (e.g., "Claude Code Jira Integration")
4. Copy the generated token

### 2. Set Environment Variables

Add these to your shell configuration file (`~/.zshrc`, `~/.bashrc`, or `~/.bash_profile`):

```bash
export JIRA_EMAIL="your-email@example.com"
export JIRA_API_TOKEN="your-api-token-here"
```

Then reload your shell:

```bash
source ~/.zshrc  # or source ~/.bashrc
```

### 3. Setup Virtual Environment and Install Dependencies

```bash
cd ~/.claude/skills/jira-issue-summary

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
uv pip install requests
```

## Usage

### As a Claude Code Skill

Simply provide a Jira URL to Claude Code:

```
Can you summarize https://hgdata.atlassian.net/browse/MITB-74
```

Claude will automatically:
1. Detect the Jira URL
2. Activate the jira-issue-summary skill
3. Fetch and display the issue details

### Manual Command Line Usage

You can also run the script directly:

```bash
cd ~/.claude/skills/jira-issue-summary
source .venv/bin/activate
python fetch_jira_issue.py "https://hgdata.atlassian.net/browse/MITB-74"
```

## Output Format

The skill returns formatted markdown with:

```markdown
# ISSUE-KEY: Issue Title

**Status:** Open
**Priority:** High
**Assignee:** John Doe
**Reporter:** Jane Smith
**Created:** 2024-01-15T10:30:00.000-0800
**Updated:** 2024-01-20T14:45:00.000-0800

## Description

[Full issue description with formatting preserved]

## Comments (3)

### Comment 1 - Alice Johnson
*Posted: 2024-01-15T11:00:00.000-0800*

[Comment text]

---

### Comment 2 - Bob Williams
*Posted: 2024-01-16T09:15:00.000-0800*

[Comment text]

---
```

## Supported URL Formats

✅ `https://domain.atlassian.net/browse/ISSUE-123`
✅ `https://subdomain.atlassian.net/browse/ABC-456`
❌ Self-hosted Jira (non-Cloud) not supported
❌ Issue key only (need full URL)

## Troubleshooting

### "Missing required environment variables"

- Ensure `JIRA_EMAIL` and `JIRA_API_TOKEN` are set in your environment
- Run `echo $JIRA_EMAIL` to verify
- Reload your shell: `source ~/.zshrc`

### HTTP 401 Unauthorized

- Your API token may be expired or invalid
- Create a new token at https://id.atlassian.com/manage-profile/security/api-tokens
- Update your environment variables

### HTTP 403 Forbidden

- You don't have permission to view this issue
- Check your Jira access rights for the project

### HTTP 404 Not Found

- The issue key doesn't exist
- Verify the issue URL is correct

## How It Works

1. **URL Parsing:** Extracts issue key (e.g., `MITB-74`) and domain from URL
2. **API Authentication:** Uses HTTP Basic Auth with email + API token
3. **Fetch Issue:** Calls Jira REST API v3 `/rest/api/3/issue/{issueKey}`
4. **Fetch Comments:** Comments are included in the issue response
5. **Format Output:** Converts ADF (Atlassian Document Format) to markdown
6. **Display:** Returns formatted markdown for easy reading

## API Rate Limits

Atlassian Cloud has rate limits (~100 requests/minute per user). This skill makes 1 API request per issue, so you shouldn't hit limits under normal usage.

## Security

- API tokens are read from environment variables
- Never log or display tokens in output
- Tokens are only sent over HTTPS to Atlassian servers
- Consider using a dedicated API token for automation

## Requirements

- Python 3.10+
- `requests` library
- Valid Jira Cloud account
- Atlassian API token

## License

Created for use with Claude Code. Modify as needed for your use case.
