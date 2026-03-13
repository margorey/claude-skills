# HG Jira CLI

Safe wrapper around `acli` for Claude Code automation.

## Guardrails

- **Approved projects only**: CPF, MITB (add more in script)
- **Approved issue types per project**: Prevents creating wrong ticket types
- **No destructive operations**: Only create and view
- **Field validation**: CPF custom fields validated before submission

## Usage

```bash
# List approved projects
./hg-jira projects

# Create a CPF ticket (requires custom fields)
./hg-jira create -p CPF -t Task \
  -s "Summary here" \
  -d "Description here" \
  --account-type "HG/Internal" \
  --feedback-type "New Feature" \
  --impacted-area "Platform"

# Create a MITB ticket (no custom fields required)
./hg-jira create -p MITB -t Task -s "Summary here"

# View a ticket
./hg-jira view CPF-123
./hg-jira view CPF-123 --json
```

## CPF Required Fields

| Field | Flag | Allowed Values |
|-------|------|----------------|
| Account Type | `--account-type` | Customer, MK Customer, TR Customer, Prospect, TR Buyer, HG/Internal |
| Feedback Type | `--feedback-type` | Data Accuracy, Data Coverage, Data Matching, Bug, New Feature, Product Feedback, Incident, New Product Request, Custom Spend, Intent Topic, Mentions Request, Task |
| Impacted Area | `--impacted-area` | API, Cloud Dynamics, Company Match, Data, Hubspot Integration, LinkedIn Integration, Platform, Platform Exports, Platform - Sales Copilot, Platform - Admin, Platform - Data Studio, Platform - Connectors, Salesforce Integration, TR Admin, TR Buyer Site, TR Data, TR Vendor Portal, Universe Deliveries (CW), Discovery, HG Focus |

## Claude Code Permissions

Add to `.claude/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "Bash(~/Code/hg-claude-skills/clis/jira/hg-jira *)"
    ]
  }
}
```

## Adding Projects

Edit `APPROVED_PROJECTS` in `hg-jira` to add new projects. For projects with custom fields, you'll need to:
1. Get the custom field IDs (use browser dev tools when creating a ticket)
2. Add field configuration similar to `CPF_FIELDS`
