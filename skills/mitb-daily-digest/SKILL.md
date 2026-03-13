---
name: mitb-daily-digest
description: Generate comprehensive daily MITB Jira board summary showing new issues, open P0/P1/Inbox items (split by recent activity), closed issues, and key insights. Use when Sam asks for MITB daily report, board summary, or issue tracker updates.
---

# MITB Board Daily Digest

Generate a comprehensive daily summary of MITB (MK - Issues Tracker bis) board activity for Support & Escalation team.

## Overview

This skill analyzes the MITB Jira board to understand:
- What issues were created since yesterday midnight
- What P0/P1/Inbox issues are currently open (split by activity)
- What issues were closed since yesterday midnight
- Priority breakdown and key insights

## Tools & Dependencies

### jira-issue-summarizer Subagent
This skill relies on the `jira-issue-summarizer` subagent which:
- Uses the `jira-issue-summary` skill (Python + Jira REST API)
- Fetches full issue data including all comments
- Generates 2-sentence summaries automatically
- Supports parallel execution (5+ agents at once)

**Location:** `~/.claude/agents/jira-issue-summarizer.md`

### Environment Requirements
- `JIRA_EMAIL` and `JIRA_API_TOKEN` must be set in `~/.zshrc`
- jira-issue-summary skill installed at `~/.claude/skills/jira-issue-summary`
- Google Docs MCP server configured for document creation

## Data Collection Methodology

### Step 1: Connect to Jira
- Use `mcp__atlassian__getAccessibleAtlassianResources` to get cloud ID for hgdata.atlassian.net
- Cloud ID: `4a4bd20b-0645-4d11-9c98-8d0285630fd4`

### Step 2: Run JQL Queries

**Section 1: New Issues Created (since yesterday midnight)**
```jql
project = MITB AND created >= startOfDay(-1d) ORDER BY created DESC
```

**Section 2A: Open P0/P1/Inbox Issues WITH activity (since yesterday)**
```jql
project = MITB AND status IN ("P0 (Action ASAP)", "P1 (Investigation < 24h)", "Inbox") AND updated >= startOfDay(-1d) ORDER BY status ASC, updated DESC
```

**Section 2B: Open P0/P1/Inbox Issues with NO activity (since yesterday)**
```jql
project = MITB AND status IN ("P0 (Action ASAP)", "P1 (Investigation < 24h)", "Inbox") AND updated < startOfDay(-1d) ORDER BY status ASC, updated DESC
```

**Section 3: Issues Closed (since yesterday midnight)**
```jql
project = MITB AND status changed TO Done AFTER startOfDay(-1d) ORDER BY updated DESC
```

**For each query:** Use `mcp__atlassian__searchJiraIssuesUsingJql` with fields `["key", "summary"]` to get issue lists

### Step 3: Fetch Issue Details Using jira-issue-summarizer Subagent

**For each issue, use the `jira-issue-summarizer` subagent:**

The jira-issue-summarizer subagent uses the jira-issue-summary skill (Python-based Jira REST API) to fetch:
- Full issue title and description
- All comments with authors and timestamps
- Metadata (status, assignee, reporter, dates)
- Automatically generates 2-sentence summaries

**Benefits over manual approaches:**
- ✅ Faster execution (direct API calls, no browser overhead)
- ✅ No token limit issues (handles large comment threads)
- ✅ More reliable (no browser rendering issues)
- ✅ Can run multiple agents in parallel for efficiency
- ✅ Consistent summary format across all issues

**For issues with no recent activity (Section 2B):** Just list with basic info from search results - no need for detailed summaries

### Step 4: Process Issues in Parallel

Launch multiple `jira-issue-summarizer` subagents in parallel (5+ at a time) for maximum efficiency:

**Processing strategy:**
1. **New issues:** Process all in parallel batches of 5
2. **Active P0/P1/Inbox issues:** Process all in parallel batches of 5
3. **Closed issues:** Process all in parallel batches of 5
4. **Stale issues:** Fetch basic metadata only (key + summary from JQL results)

**Example parallel invocation:**
```
Launch 5 agents simultaneously, each analyzing a different issue URL
Wait for all to complete
Launch next batch of 5
Repeat until all issues processed
```

**Execution time with parallel processing:** 10-15 minutes (vs 30-45 minutes sequential)

### Step 5: Generate 2-Sentence Summaries

The jira-issue-summarizer subagent automatically creates:
- **First sentence:** What's the issue/what happened/what problem is being reported
- **Second sentence:** Current status/what's being done/resolution/next steps

**Summary guidelines:**
- Prioritize recent comments (most important)
- Include tenant IDs and customer names
- Mention assignees and key contributors
- Focus on actionable information

## Report Structure

**IMPORTANT:** The report should be **scannable and action-focused**. Prioritize critical issues at the top, use bullet points for quick scanning, and minimize information overload by grouping similar items and using collapsible sections.

```markdown
# Support & Escalation - Daily Summary YYYY-MM-DD

## 🚨 Critical Issues Requiring Immediate Action (P0)

[List ALL P0 issues here first, regardless of whether they're new, active, or stale]

**MITB-XXX:** [Brief title]
- **Impact:** [Business/customer impact - why this is P0]
- **Assignee:** [Name or "Unassigned"]
- **Summary:** [One-line what's happening]
- **Status:** [Current state and next steps]
- **Created:** [Date if NEW this period]

---

## 📊 Statistics & Overview

**Reporting Period:** [Date] - [Date]

**Issue Counts:**
- 🆕 New: X | ✅ Closed: X | 🔥 Active P0/P1/Inbox: X | ⏸️ Stale (no activity): X

**Priority Breakdown (New Issues):**
- P0: X | P1: X | Inbox: X

---

## 💡 Key Insights & Trends

**High-Impact Themes:**
1. [Major theme - e.g., Halcyon onboarding crisis with multiple P0s]
2. [Major theme - e.g., Data quality issues (duplicate events)]
3. [Major theme - e.g., Infrastructure scaling (Avalara timeouts)]
4. [Major theme - e.g., Recurring patterns (MDI varchar, Airflow)]

**Trending Issues:**
- [Pattern or concern requiring attention]
- [Improvement opportunity]

---

## 📥 New Issues This Week (X)

### P0 Priority (X issues)
[List P0s briefly - full details are in Critical section above]
- **MITB-XXX:** [Title] - *See Critical Issues section*

### P1 Priority (X issues)
[Bullet list format for scannability]

- **MITB-XXX:** [Title] | Assignee: [Name]
  *Brief one-line summary*

- **MITB-XXX:** [Title] | Assignee: [Name]
  *Brief one-line summary*

### Inbox (X issues)
[Bullet list format]

- **MITB-XXX:** [Title]
  *Brief one-line summary*

---

## 🔄 Active P0/P1/Inbox Issues WITH Recent Activity (X)

[Group by priority, bullet list format for scannability]

### P0 Issues
[Already covered in Critical section above - just reference them]
- See Critical Issues section above

### P1 Issues (X)

- **MITB-XXX:** [Title] | Assignee: [Name]
  *Brief summary and current status*

### Inbox Issues (X)

- **MITB-XXX:** [Title] | Assignee: [Name]
  *Brief summary*

---

## ✅ Resolved This Week (X)

**Highlights:**
- ✅ [Key resolution 1 - e.g., "Halcyon data-workers merge fixed"]
- ✅ [Key resolution 2]
- ✅ [Key resolution 3]

**All Closed Issues:**

- **MITB-XXX:** [Title] | Assignee: [Name]
  *Brief resolution summary*

---

## ⏸️ Stale Issues (No Activity Since [Date]) - X Issues

*These issues have had no updates in the reporting period:*

**By Priority:**
- **P0 (X):** MITB-XXX, MITB-XXX
- **P1 (X):** MITB-XXX, MITB-XXX, MITB-XXX (show first 5, then count)
- **Inbox (X):** MITB-XXX, MITB-XXX (show first 3, then count)

**Note:** Consider weekly triage to close or escalate stale issues

---

## 🎯 Action Items & Recommendations

### Immediate Attention Required
1. **[MITB-XXX]:** [What needs to happen and why it's urgent]
2. **[MITB-XXX]:** [What needs to happen]

### Resource Scaling Needs
1. [Infrastructure/capacity need with specific recommendation]
2. [Budget/team need]

### Process Improvements
1. [Workflow improvement to prevent recurring issues]
2. [Tooling/monitoring enhancement]

### Stale Backlog Management
- **Recommendation:** [Specific action - e.g., "Weekly triage for 37 stale issues"]

---

## 📎 Detailed Issue Summaries (Appendix)

<details>
<summary>Expand for full 2-sentence summaries of all issues</summary>

### New Issues - Full Details

**MITB-XXX:** [Full title]
**Status:** [Status] | **Assignee:** [Name] | **Created:** [Date]

[Full 2-sentence summary from jira-issue-summarizer]

---

[Repeat for all new issues]

### Closed Issues - Full Details

[Full details for closed issues]

### Active Issues - Full Details

[Full details for active issues]

</details>

---

*Report generated: [Date]*
*Powered by Claude Code*
```

## Format Guidelines

**Visual Hierarchy:**
1. P0 Critical section first - ALWAYS
2. Statistics for quick scanning
3. Key insights for context
4. Grouped sections with clear priorities
5. Appendix with full details (collapsible)

**Scannability:**
- Use bullet points extensively
- One-line summaries for non-critical items
- Group similar items together
- Use emojis sparingly for visual anchors
- Highlight NEW items in existing sections

**Information Density:**
- P0s: Full context (impact, status, next steps)
- P1s: Brief summary (1 line + assignee)
- Inbox: Very brief (title + one-line)
- Stale: Just count and list ticket numbers
- Closed: Highlights only, details in appendix

## Output Location

Create the final report as a Google Doc using:
```
mcp__pipedream-googledocs__google_docs-create-document
```

**Title format:** "Support & Escalation - Daily summary YYYY-MM-DD"

**Process:**
1. Compile all summaries into a markdown report
2. Save markdown file locally for reference
3. Create Google Doc with the full content using the MCP tool
4. Provide document ID and link to user

**Note:** The MCP Google Docs tool works reliably for document creation and handles long documents well.

## Important Notes

1. **Time Window:** Always use "since yesterday midnight" = `startOfDay(-1d)` in JQL, not 24 hours
2. **Status Names:** P0/P1 are STATUS values, not priority field:
   - "P0 (Action ASAP)"
   - "P1 (Investigation < 24h)"
   - "P2"
   - "Inbox"
   - "Done"
3. **Parallel Processing:** Always run 5+ subagents in parallel to maximize efficiency
4. **Priority Order:** Process P0s first, then new issues, then P1s, then closed issues
5. **Stale Issues:** Issues with no activity just need listing with basic info, not detailed analysis
6. **Skip P2 Issues:** Per user request, skip detailed research on P2 priority issues

## Execution Time

- **Full process (with parallel subagents):** 10-15 minutes
- **Sequential processing (if needed):** 25-35 minutes
- **Report compilation & Google Doc creation:** 2-3 minutes
- **Total end-to-end:** ~15-20 minutes

## Success Criteria

✅ All 4 JQL queries executed successfully
✅ Issue counts accurate for each section
✅ All issues processed using jira-issue-summarizer subagent
✅ P0 issues have detailed summaries
✅ New and closed issues have 2-sentence summaries
✅ Stale P1 backlog identified and listed
✅ Key insights and action items included
✅ Google Doc created successfully via MCP tool
✅ Processing completed in under 20 minutes with parallel execution
✅ Local markdown file saved for reference
