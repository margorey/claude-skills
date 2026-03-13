---
name: pm
description: Create PRDs from transcripts and optionally file Jira tickets. Use when user shares meeting transcripts, product discussions, or feature conversations and wants to capture them as structured documentation.
---

# Product Manager Skill

Turn product conversations into PRDs and Jira tickets.

## Prerequisites

User must have installed:
- `acli` (Atlassian CLI) - authenticated to HG Jira
- `hg-jira` CLI from `hg-claude-skills/clis/jira/` - added to PATH

## When to Use

- User shares a meeting transcript or recording notes
- User describes a feature request or product discussion
- User asks to "capture this" or "create a PRD"

## Workflow

### 1. Understand the Input
- Read the transcript/notes carefully
- Identify: problem, goals, proposed solution, stakeholders, scope
- Ask clarifying questions if context is missing

### 2. Draft PRD
Save to `~/Downloads/prd-[feature-name].md` with this structure:

```markdown
# [Feature Name] PRD

## Problem
[1-2 sentences on what's broken or missing]

## Goal
- [Measurable outcome 1]
- [Measurable outcome 2]

## Solution
[Numbered steps of how it works]

## Out of Scope
- [What we're NOT doing]

## Stakeholders
- Sales POC: [name]
- PM: [name]
- Engineering: TBD
```

### 3. Review with User
- Share the draft location
- Wait for edits/feedback
- Iterate as needed

### 4. Create Jira Ticket (only when asked)
**Always ask before creating a ticket.**

Use the hg-jira CLI:
```bash
hg-jira create \
  -p CPF \
  -t Task \
  -s "[Summary]" \
  -d "[Description from PRD]" \
  --account-type "[value]" \
  --feedback-type "[value]" \
  --impacted-area "[value]"
```

### 5. Update Existing Ticket
```bash
hg-jira update [TICKET-KEY] -d "[Updated description]"
```

## CPF Field Values

**Account Type** (recommend based on context):
- `HG/Internal` - internal requests from HG teams
- `Customer` - existing customer feedback
- `MK Customer` - MadKudu customer feedback
- `Prospect` - potential customer feedback
- `TR Customer` - TrustRadius customer
- `TR Buyer` - TrustRadius buyer

**Feedback Type** (recommend based on content):
- `New Feature` - new capability
- `Product Feedback` - improvement to existing feature
- `Bug` - something broken
- `Data Accuracy` - data quality issue
- `Data Coverage` - missing data
- `Incident` - urgent issue

**Impacted Area** (recommend based on product area):
- `Platform` - general HG360 platform
- `Platform - Sales Copilot` - sales copilot features
- `Platform - Data Studio` - data studio features
- `Platform - Admin` - admin features
- `Platform - Connectors` - integrations
- `Platform Exports` - export functionality
- `API` - API-related
- `Data` - data pipeline
- `Salesforce Integration` - SF connector
- `Discovery` - discovery product

## Example

**Input:** User shares transcript about credit estimation tool for renewals

**Output:**
1. Draft PRD to `~/Downloads/prd-credit-estimator.md`
2. Ask: "PRD draft ready at ~/Downloads/prd-credit-estimator.md - review and let me know when ready to create ticket"
3. When approved, recommend: Account Type: HG/Internal, Feedback Type: New Feature, Impacted Area: Platform
4. Create ticket after user confirms

## Important

- Never create tickets without asking first
- Always recommend field values based on context
- Keep PRDs concise - no fluff
- Use ## for section headers in Jira descriptions (bold doesn't render due to acli limitation)
