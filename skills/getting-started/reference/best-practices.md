# Skill Best Practices Summary

Key principles from Anthropic's skill authoring guide, tailored for HG claude-skills repository.

## Contents
- [Core Principles](#core-principles)
- [Skill Structure](#skill-structure)
- [Progressive Disclosure](#progressive-disclosure)
- [Writing Effective Descriptions](#writing-effective-descriptions)
- [Common Patterns](#common-patterns)
- [Anti-Patterns to Avoid](#anti-patterns-to-avoid)

## Core Principles

### 1. Concise is Key

Only add context Claude doesn't already have. Challenge each piece of information:
- "Does Claude really need this explanation?"
- "Can I assume Claude knows this?"
- "Does this paragraph justify its token cost?"

**Good** (concise):
````markdown
## Extract text from PDFs

Use pdfplumber:
```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

**Bad** (too verbose):
```markdown
PDF (Portable Document Format) files are a common file format...
You'll need to use a library. There are many libraries available...
First, you'll need to install it using pip...
```

### 2. Keep SKILL.md Under 500 Lines

Use progressive disclosure for larger skills:
- Keep SKILL.md as overview/table of contents
- Move details to reference files
- Link to reference files as needed

### 3. Always Write in Third Person

**Good**: "Processes Excel files and generates reports"
**Bad**: "I can help you process Excel files"
**Bad**: "You can use this to process Excel files"

## Skill Structure

### YAML Frontmatter Requirements

```yaml
---
name: skill-name                # lowercase, numbers, hyphens only
description: Brief description  # What it does + when to use it
allowed-tools: Read, Bash       # Optional: specific tools
---
```

**Name rules**:
- Maximum 64 characters
- Lowercase letters, numbers, hyphens only
- No XML tags, no reserved words (anthropic, claude)
- Use gerund form: `processing-pdfs`, `analyzing-data`

**Description rules**:
- Maximum 1024 characters
- Must be non-empty, no XML tags
- Include BOTH what it does AND when to use it
- Third person only

### Directory Structure Pattern

```
skill-name/
├── SKILL.md              # Main file (< 500 lines)
└── reference/           # Details loaded as needed
    ├── guide.md         # Detailed instructions
    ├── examples.md      # Usage examples
    └── api-reference.md # API/schema details
```

## Progressive Disclosure

### Pattern 1: High-level Guide with References

````markdown
# PDF Processing

## Quick start
[Basic code example]

## Advanced features
**Form filling**: See [reference/forms.md](reference/forms.md)
**API reference**: See [reference/api.md](reference/api.md)
````

### Pattern 2: Domain-specific Organization

Good for skills covering multiple domains:

```
bigquery-skill/
├── SKILL.md
└── reference/
    ├── finance.md   # Revenue, billing metrics
    ├── sales.md     # Opportunities, pipeline
    └── product.md   # API usage, features
```

### Keep References One Level Deep

**Good**:
```
SKILL.md → reference/guide.md
SKILL.md → reference/examples.md
```

**Bad** (too deep):
```
SKILL.md → advanced.md → details.md → actual info
```

### Add Table of Contents for Long Files

For reference files >100 lines:

```markdown
# API Reference

## Contents
- Authentication and setup
- Core methods
- Advanced features
- Error handling

## Authentication and setup
...
```

## Writing Effective Descriptions

Include what the skill does AND specific triggers:

**Good**:
```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**Bad**:
```yaml
description: Helps with documents
```

## Common Patterns

### Template Pattern (for structured output)

````markdown
## Report structure

Use this template:
```markdown
# [Analysis Title]

## Executive Summary
[One-paragraph overview]

## Key Findings
- Finding 1 with data
- Finding 2 with data
```
````

### Examples Pattern (for output quality)

````markdown
## Commit message format

**Example 1:**
Input: Added user authentication
Output:
```
feat(auth): implement JWT authentication
Add login endpoint and token validation
```
````

### Workflow Pattern (for multi-step tasks)

```markdown
## Workflow

1. Analyze the form (run analyze.py)
2. Create mapping (edit fields.json)
3. Validate mapping (run validate.py)
4. Fill form (run fill.py)
5. Verify output (run verify.py)

If validation fails at step 3, return to step 2.
```

## Anti-Patterns to Avoid

### ❌ Don't Use Windows-style Paths

- ✅ Good: `reference/guide.md`
- ❌ Bad: `reference\guide.md`

### ❌ Don't Offer Too Many Options

- ✅ Good: "Use pdfplumber for text extraction"
- ❌ Bad: "You can use pypdf, or pdfplumber, or PyMuPDF, or..."

### ❌ Don't Include Time-sensitive Info

- ✅ Good: Use "old patterns" section with details
- ❌ Bad: "If you're doing this before August 2025..."

### ❌ Don't Mix Terminology

Pick one term and stick with it:
- ✅ Good: Always use "field"
- ❌ Bad: Mix "field", "box", "element", "control"

### ❌ Don't Nest References Too Deep

- ✅ Good: All references one level from SKILL.md
- ❌ Bad: SKILL.md → ref1.md → ref2.md → actual content

## Testing Checklist

Before submitting:
- [ ] Description includes what skill does AND when to use it
- [ ] SKILL.md body under 500 lines
- [ ] All file references one level deep
- [ ] Consistent terminology throughout
- [ ] Examples are concrete, not abstract
- [ ] No time-sensitive information
- [ ] All paths use forward slashes
- [ ] Tested with real usage scenarios

## Further Reading

Official Anthropic documentation:
- [Skills Overview](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)
- [Best Practices](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Quickstart](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/quickstart)
