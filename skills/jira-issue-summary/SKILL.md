---
name: jira-issue-summary
description: Fetch and summarize Jira issues from URLs. Extracts title, description, and all comments from any Jira Cloud issue URL (e.g., https://hgdata.atlassian.net/browse/MITB-74). Use when Sam provides a Jira URL or asks to analyze/summarize a specific Jira issue.
---

# Jira Issue Summary

Extract complete issue details (title, description, comments) from any Jira Cloud URL.

## Overview

This skill fetches comprehensive issue data from Jira Cloud using the REST API v3, including:
- Issue title (summary)
- Full description with formatting
- All comments with authors and timestamps
- Metadata (status, priority, assignee, reporter, dates)

## When to Use

Activate this skill when:
- User provides a Jira URL like `https://*.atlassian.net/browse/ISSUE-KEY`
- User asks to "summarize", "analyze", or "show" a specific Jira issue
- User needs to review issue details and discussion history

## Prerequisites

**Environment Variables Required:**
- `JIRA_EMAIL`: User's Atlassian account email
- `JIRA_API_TOKEN`: API token from https://id.atlassian.com/manage-profile/security/api-tokens

**Dependencies:**
- Python 3.10+
- `requests` library

## Execution Steps

### 1. Verify Environment Setup

```bash
# Check if environment variables are set
echo "Checking JIRA credentials..."
if [ -z "$JIRA_EMAIL" ] || [ -z "$JIRA_API_TOKEN" ]; then
    echo "ERROR: Missing required environment variables"
    echo "Please set JIRA_EMAIL and JIRA_API_TOKEN in your shell environment"
    echo ""
    echo "To create an API token:"
    echo "1. Go to https://id.atlassian.com/manage-profile/security/api-tokens"
    echo "2. Click 'Create API token'"
    echo "3. Copy the token and add to your environment:"
    echo "   export JIRA_EMAIL='your-email@example.com'"
    echo "   export JIRA_API_TOKEN='your-token-here'"
    exit 1
fi
```

### 2. Setup Virtual Environment (One-time setup)

```bash
# Navigate to skill directory
cd ~/.claude/skills/jira-issue-summary

# Create virtual environment if not already created
if [ ! -d ".venv" ]; then
    uv venv
    source .venv/bin/activate
    uv pip install requests
fi
```

### 3. Run the Fetch Script

```bash
# Navigate to skill directory and activate virtual environment
cd ~/.claude/skills/jira-issue-summary
source .venv/bin/activate

# Execute with the Jira URL provided by user
python fetch_jira_issue.py "<JIRA_URL>"
```

**Example:**
```bash
python fetch_jira_issue.py "https://hgdata.atlassian.net/browse/MITB-74"
```

### 4. Parse and Present Output

The script outputs formatted markdown with:
- **Header:** Issue key and title
- **Metadata:** Status, priority, assignee, reporter, dates
- **Description:** Full issue description (converted from ADF to markdown)
- **Comments:** All comments with authors and timestamps

**Present this output to the user directly.**

## Output Format

```markdown
# ISSUE-KEY: Issue Title

**Status:** Status Name
**Priority:** Priority Level
**Assignee:** Assignee Name
**Reporter:** Reporter Name
**Created:** ISO timestamp
**Updated:** ISO timestamp

## Description

[Issue description in markdown format]

## Comments (N)

### Comment 1 - Author Name
*Posted: ISO timestamp*

[Comment text in markdown format]

---

### Comment 2 - Author Name
*Posted: ISO timestamp*

[Comment text in markdown format]

---
```

## Error Handling

### Missing Credentials
If `JIRA_EMAIL` or `JIRA_API_TOKEN` are not set:
- Display clear error message
- Provide instructions on how to create API token
- Do NOT proceed with the request

### Invalid URL
If URL doesn't match pattern `https://*.atlassian.net/browse/ISSUE-KEY`:
- Inform user of the correct format
- Ask for a valid Jira Cloud URL

### HTTP 401 Unauthorized
- API token may be expired or invalid
- Ask user to verify credentials or generate a new token

### HTTP 404 Not Found
- Issue key doesn't exist or user doesn't have access
- Verify the issue key and user's permissions in Jira

### HTTP 403 Forbidden
- User doesn't have permission to view this issue
- Ask user to check their Jira access rights

## Important Notes

1. **Authentication:** Uses HTTP Basic Auth with email + API token (recommended by Atlassian)
2. **API Version:** Uses Jira REST API v3 (current stable version)
3. **Rate Limits:** Atlassian Cloud has rate limits (~100 requests/minute per user)
4. **ADF Format:** Jira uses Atlassian Document Format (ADF) - script converts to markdown
5. **Privacy:** Never log or display the API token in output

## Supported URL Formats

✅ `https://domain.atlassian.net/browse/ISSUE-123`
✅ `https://subdomain.atlassian.net/browse/ABC-456`
❌ `https://jira.company.com/browse/ISSUE-123` (self-hosted Jira Server/Data Center not supported)
❌ `ISSUE-123` (issue key only - need full URL)

## Success Criteria

✅ Issue data fetched successfully from Jira API
✅ Title, description, and all comments extracted
✅ Markdown formatted output presented to user
✅ Comments include author names and timestamps
✅ ADF content converted to readable markdown
