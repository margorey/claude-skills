---
name: databricks-hg
description: Query and analyze HG Insights Revenue Operations data in Databricks (rev_ops_prod catalog). Use when analyzing sales data, opportunities, leads, accounts, contacts, pipeline metrics, conversion rates, or any GTM (go-to-market) analytics. Provides access to Salesforce data, marketing events, and business intelligence tables.
allowed-tools: Read, Bash, Grep, Glob
---

# Databricks HG Revenue Operations Data Warehouse

Query HG Insights Revenue Operations data in the **rev_ops_prod** catalog.

## Prerequisites

**First time using Databricks?** See [SETUP.md](SETUP.md) for complete Mac setup instructions.

## Connection

Authentication configured via Databricks CLI with your HG email as the profile name.

Connection details:
- Host: `https://hginsights-rev-ops-prod.cloud.databricks.com`
- Catalog: `rev_ops_prod`
- Profile: Your HG email (e.g., `yourname@hginsights.com`)
- Default profile set via `DATABRICKS_CONFIG_PROFILE` environment variable

## Catalog Structure

The `rev_ops_prod` catalog contains three main schemas organized by data maturity:

### gtm_raw
Raw landing zone for Fivetran ingestion from Salesforce and other sources. Contains 100+ tables including:
- `account` (232 columns) - Salesforce account data with HG enrichments
- `opportunity` - Sales opportunities
- `contact` - Contact records
- `lead` - Lead records
- `task` - Tasks and activities
- `event` - Calendar events
- Many other Salesforce objects

### gtm_core
Cleaned, standardized, and joined data. Core dimensional model:
- `dim_account` - Account dimension
- `dim_contact` - Contact dimension
- `dim_lead` - Lead dimension
- `fct_opportunity` - Opportunity facts
- `fct_opportunity_stage_history` - Stage transition history
- `fct_event` - Event facts
- `fct_task` - Task facts
- `fct_lead` - Lead facts

### gtm_mart
Reporting and AI-ready tables built from gtm_core:
- `mart_lead_conversion` - Lead conversion metrics
- `mart_meeting_conversion` - Meeting-to-opportunity conversion
- `mart_new_business_pipeline` - New business pipeline analysis
- `mart_pipeline_health` - Pipeline health indicators
- `mart_sales_velocity` - Sales velocity metrics

## Quick Start with Databricks CLI

Once authenticated (see [SETUP.md](SETUP.md)), the `DATABRICKS_CONFIG_PROFILE` environment variable eliminates the need to specify `--profile` on every command.

### List available resources

```bash
# List all catalogs
databricks catalogs list

# List schemas in rev_ops_prod
databricks schemas list rev_ops_prod

# List tables in a schema
databricks tables list rev_ops_prod gtm_core
databricks tables list rev_ops_prod gtm_mart
```

### Get table metadata

```bash
# Get detailed table information including schema
databricks tables get rev_ops_prod.gtm_core.dim_account

# Get table with JSON output for easier parsing
databricks tables get rev_ops_prod.gtm_core.fct_opportunity -o json
```

### Execute SQL queries

**Via CLI** (programmatic access):

```bash
# List warehouses
databricks warehouses list

# Run query
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "YOUR_WAREHOUSE_ID",
  "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account",
  "wait_timeout": "30s"
}'
```

For complete CLI query guide, see [CLI_QUERIES.md](CLI_QUERIES.md)

**Via Web UI** (interactive):
- https://hginsights-rev-ops-prod.cloud.databricks.com
- SQL Editor for running queries
- Catalogs for browsing schema

See [QUERY_EXAMPLES.md](QUERY_EXAMPLES.md) for SQL patterns and common analyses.

## Common Analysis Patterns

### Account Analysis

Most account data lives in `gtm_raw.account` or `gtm_core.dim_account`:

Key account fields:
- `name` - Company name
- `hg_insights_hg_id_c` - HG company ID for joining with HG data warehouse
- `platform_vendor_id_c` - Vendor ID if account is a vendor
- `segment_c` / `account_segment_c` - Market segment classification
- `number_of_employees` - Employee count
- `annual_revenue` - Company revenue
- `industry` - Industry classification

### Opportunity Analysis

Core tables:
- `gtm_core.fct_opportunity` - Current opportunity state
- `gtm_core.fct_opportunity_stage_history` - Stage transitions over time

Key opportunity fields:
- `stage_name` - Current sales stage
- `amount` - Deal value
- `close_date` - Expected close date
- `is_won` / `is_closed` - Status flags
- `account_id` - Link to account dimension

### Pipeline Metrics

Use the mart tables for pre-calculated metrics:
- `gtm_mart.mart_pipeline_health` - Pipeline health scores
- `gtm_mart.mart_sales_velocity` - How fast deals move through pipeline
- `gtm_mart.mart_new_business_pipeline` - New business tracking

### Joining with HG Data

To join Databricks data with HG ClickHouse data:

1. Export relevant company IDs from Databricks using `hg_insights_hg_id_c` field
2. Use those IDs to filter ClickHouse queries on `company_id`
3. Combine results for enriched analysis

Example workflow:
```bash
# 1. Get HG IDs for target accounts from Databricks
# 2. Query ClickHouse for install/spend data using those company_id values
# 3. Combine for account intelligence analysis
```

## Schema Discovery

To understand table structure before querying:

```bash
# Get full table metadata including all columns
databricks tables get rev_ops_prod.gtm_raw.account -o json

# The output includes:
# - columns[] - All column definitions with types
# - table_type - MANAGED, VIEW, etc.
# - owner - Table owner
# - comment - Table description
```

## Best Practices

1. **Start with mart tables** - Pre-aggregated for common analyses
2. **Use core for joins** - Dimensional model optimized for relationships
3. **Raw for source fields** - Access original Salesforce fields not in core/mart
4. **Check table metadata first** - Use `databricks tables get` to understand structure
5. **Profile is set by default** - `DATABRICKS_CONFIG_PROFILE` env var eliminates need for `--profile` flag

## Common Use Cases

### Sales Performance Analysis
- Query `mart_sales_velocity` for deal velocity metrics
- Join `fct_opportunity` with `dim_account` for win rate by segment

### Lead Conversion Analysis
- Use `mart_lead_conversion` for conversion funnel metrics
- Track `fct_lead` through stages to `fct_opportunity`

### Account Intelligence
- Join `dim_account` HG ID with ClickHouse install/spend data
- Enrich accounts with technology usage and spend patterns

### Activity Analysis
- Query `fct_event` and `fct_task` for sales activity metrics
- Join with opportunities to correlate activity with outcomes

## Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues and solutions.

**Quick checks:**
- Verify profile exists: `cat ~/.databrickscfg`
- Check env var: `echo $DATABRICKS_CONFIG_PROFILE`
- Test connection: `databricks current-user me`

## Reference

For detailed information, see:
- **[SETUP.md](SETUP.md)** - Complete setup guide for Mac users
- **[CLI_QUERIES.md](CLI_QUERIES.md)** - Execute SQL queries via Databricks CLI
- **[QUERY_EXAMPLES.md](QUERY_EXAMPLES.md)** - SQL query patterns and examples
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues and solutions
- **Web UI**: https://hginsights-rev-ops-prod.cloud.databricks.com/explore/data
- **Data Team**: Contact Elia Kemp for schema documentation or access issues
