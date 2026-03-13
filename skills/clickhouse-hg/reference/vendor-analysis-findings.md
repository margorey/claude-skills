# Vendor Analysis Findings

## Issue: vendor_company_id Points to Wrong Records

**Date:** October 29, 2025

### Problem

The `vendor_company_id` field in `install_global` can link to incorrect company records when multiple records exist for the same domain.

### Example: achievers.com

Two records exist for `achievers.com`:

1. **Achievers LLC** - 250 employees, $54M revenue (correct/main entity)
2. **Achievers Corp.** - 1 employee, $3M revenue (subsidiary/outdated)

Vendor record points to **#2** (1 employee) instead of **#1** (250 employees).

### Root Cause

Original two-method approach:
- Method 1: Direct `vendor_company_id` link (no validation it's the best match)
- Method 2: URL matching with `argMax()` (only for unlinked vendors)

Method 1 takes precedence, so better URL matches are never used.

### Solution

Use URL-only matching with `argMax(c.field, c.employees_min)` for all vendors:
- Consistent logic
- Always selects largest/primary entity  
- More accurate firmographics
- Simpler query

### Key Learning

When multiple records exist per domain, URL matching with `argMax(employees_min)` provides better consistency than direct ID links. The largest entity is typically the most representative.
