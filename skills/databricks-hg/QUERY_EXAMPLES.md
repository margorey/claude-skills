# Databricks Query Examples

Common query patterns for analyzing HG Insights Revenue Operations data.

## Quick Reference: Schema Layers

Choose the right schema for your use case:

- **gtm_mart**: Start here for pre-built analytics (conversion rates, pipeline metrics, velocity)
- **gtm_core**: Use for custom joins and analyses (dimensional model)
- **gtm_raw**: Access when you need original Salesforce fields not in core/mart

## Executing SQL Queries

### Via Databricks CLI (Programmatic)

Execute queries directly from the command line using the Databricks API:

```bash
# First, get available warehouse IDs
databricks warehouses list

# Execute a query (replace WAREHOUSE_ID with actual ID)
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "YOUR_WAREHOUSE_ID",
  "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account WHERE type = '\''Customer'\''",
  "wait_timeout": "30s"
}'

# Extract just the results using jq
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "YOUR_WAREHOUSE_ID",
  "statement": "YOUR_SQL_HERE",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array'
```

**Key points:**
- Use `'\''` to escape single quotes in SQL strings within the JSON
- Results are in `.result.data_array[]`
- Column names are in `.manifest.schema.columns[]`
- Increase `wait_timeout` for longer queries

### Via Web UI (Interactive)

The easiest way for exploration and ad-hoc analysis:

1. Go to https://hginsights-rev-ops-prod.cloud.databricks.com
2. Click "SQL Editor" in the left sidebar
3. Select a SQL warehouse (or create one if needed)
4. Write your query using the catalog browser on the right
5. Run and export results

**Tip:** The catalog browser shows all available tables and their columns - use it to explore the schema!

## Common Query Patterns

### Account Analysis

#### List all accounts with HG data

```sql
SELECT
    id,
    name,
    hg_insights_hg_id_c AS hg_company_id,
    industry,
    number_of_employees,
    annual_revenue,
    segment_c,
    account_segment_c
FROM rev_ops_prod.gtm_raw.account
WHERE is_deleted = FALSE
    AND hg_insights_hg_id_c IS NOT NULL
LIMIT 100;
```

#### Accounts by segment

```sql
SELECT
    account_segment_c AS segment,
    COUNT(*) AS account_count,
    AVG(number_of_employees) AS avg_employees,
    AVG(annual_revenue) AS avg_revenue
FROM rev_ops_prod.gtm_raw.account
WHERE is_deleted = FALSE
    AND account_segment_c IS NOT NULL
GROUP BY account_segment_c
ORDER BY account_count DESC;
```

#### Accounts that are also vendors

```sql
SELECT
    name,
    platform_vendor_id_c,
    industry,
    website,
    number_of_employees
FROM rev_ops_prod.gtm_raw.account
WHERE is_deleted = FALSE
    AND platform_vendor_id_c IS NOT NULL
ORDER BY name;
```

### Opportunity Analysis

#### Open opportunities by stage

```sql
SELECT
    stage_name,
    COUNT(*) AS opportunity_count,
    SUM(amount) AS total_value,
    AVG(amount) AS avg_deal_size
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE is_closed = FALSE
GROUP BY stage_name
ORDER BY opportunity_count DESC;
```

#### Recent wins

```sql
SELECT
    opportunity_name,
    account_name,
    amount,
    close_date,
    stage_name
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE is_won = TRUE
    AND close_date >= CURRENT_DATE - INTERVAL 30 DAYS
ORDER BY close_date DESC;
```

#### Win rate by segment

```sql
SELECT
    a.account_segment_c AS segment,
    COUNT(*) AS total_opps,
    SUM(CASE WHEN o.is_won THEN 1 ELSE 0 END) AS won_opps,
    ROUND(SUM(CASE WHEN o.is_won THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS win_rate_pct
FROM rev_ops_prod.gtm_core.fct_opportunity o
JOIN rev_ops_prod.gtm_core.dim_account a ON o.account_id = a.account_id
WHERE o.is_closed = TRUE
    AND a.account_segment_c IS NOT NULL
GROUP BY a.account_segment_c
ORDER BY win_rate_pct DESC;
```

### Pipeline Analysis

#### Current pipeline by owner

```sql
SELECT
    owner_name,
    COUNT(*) AS opportunity_count,
    SUM(amount) AS pipeline_value,
    AVG(amount) AS avg_deal_size
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE is_closed = FALSE
GROUP BY owner_name
ORDER BY pipeline_value DESC;
```

#### Pipeline by expected close month

```sql
SELECT
    DATE_TRUNC('month', close_date) AS close_month,
    COUNT(*) AS opportunity_count,
    SUM(amount) AS expected_value,
    AVG(amount) AS avg_deal_size
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE is_closed = FALSE
    AND close_date >= CURRENT_DATE
GROUP BY DATE_TRUNC('month', close_date)
ORDER BY close_month;
```

#### Aging pipeline (deals open > 90 days)

```sql
SELECT
    opportunity_name,
    account_name,
    stage_name,
    amount,
    created_date,
    DATEDIFF(CURRENT_DATE, created_date) AS days_open
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE is_closed = FALSE
    AND DATEDIFF(CURRENT_DATE, created_date) > 90
ORDER BY days_open DESC;
```

### Lead Analysis

#### Lead conversion funnel

```sql
SELECT
    status,
    COUNT(*) AS lead_count
FROM rev_ops_prod.gtm_core.fct_lead
GROUP BY status
ORDER BY lead_count DESC;
```

#### Leads by source

```sql
SELECT
    lead_source,
    COUNT(*) AS lead_count,
    SUM(CASE WHEN is_converted THEN 1 ELSE 0 END) AS converted_count,
    ROUND(SUM(CASE WHEN is_converted THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS conversion_rate_pct
FROM rev_ops_prod.gtm_core.fct_lead
WHERE lead_source IS NOT NULL
GROUP BY lead_source
ORDER BY lead_count DESC;
```

### Activity Analysis

#### Meeting volume by owner

```sql
SELECT
    owner_name,
    COUNT(*) AS meeting_count,
    COUNT(DISTINCT account_id) AS unique_accounts
FROM rev_ops_prod.gtm_core.fct_event
WHERE event_type = 'Meeting'
    AND start_date >= CURRENT_DATE - INTERVAL 30 DAYS
GROUP BY owner_name
ORDER BY meeting_count DESC;
```

#### Task completion rate

```sql
SELECT
    status,
    COUNT(*) AS task_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS pct_of_total
FROM rev_ops_prod.gtm_core.fct_task
WHERE created_date >= CURRENT_DATE - INTERVAL 30 DAYS
GROUP BY status
ORDER BY task_count DESC;
```

## Pre-Built Mart Queries

The mart tables have pre-aggregated metrics - use these for common reporting needs.

### Lead Conversion Metrics

```sql
SELECT *
FROM rev_ops_prod.gtm_mart.mart_lead_conversion
ORDER BY conversion_date DESC
LIMIT 100;
```

### Sales Velocity

```sql
SELECT *
FROM rev_ops_prod.gtm_mart.mart_sales_velocity
WHERE velocity_date >= CURRENT_DATE - INTERVAL 90 DAYS
ORDER BY velocity_date DESC;
```

### Pipeline Health

```sql
SELECT *
FROM rev_ops_prod.gtm_mart.mart_pipeline_health
WHERE health_score < 70  -- Focus on unhealthy pipeline
ORDER BY health_score ASC;
```

### New Business Pipeline

```sql
SELECT *
FROM rev_ops_prod.gtm_mart.mart_new_business_pipeline
WHERE pipeline_date >= CURRENT_DATE - INTERVAL 30 DAYS
ORDER BY pipeline_date DESC;
```

## Advanced Patterns

### Stage Velocity Analysis

Track how long deals spend in each stage:

```sql
SELECT
    from_stage,
    to_stage,
    COUNT(*) AS transition_count,
    AVG(DATEDIFF(transition_date, previous_transition_date)) AS avg_days_in_stage
FROM rev_ops_prod.gtm_core.fct_opportunity_stage_history
WHERE from_stage IS NOT NULL
GROUP BY from_stage, to_stage
ORDER BY from_stage, to_stage;
```

### Multi-Touch Attribution

See all activities associated with an opportunity:

```sql
WITH opportunity_context AS (
    SELECT
        opportunity_id,
        opportunity_name,
        account_name,
        amount,
        created_date,
        close_date
    FROM rev_ops_prod.gtm_core.fct_opportunity
    WHERE opportunity_id = 'YOUR_OPP_ID_HERE'
)
SELECT
    oc.*,
    e.event_type,
    e.subject,
    e.start_date AS activity_date,
    e.owner_name AS activity_owner
FROM opportunity_context oc
LEFT JOIN rev_ops_prod.gtm_core.fct_event e
    ON oc.opportunity_id = e.opportunity_id
ORDER BY e.start_date;
```

### Cohort Analysis

Analyze opportunity outcomes by creation month:

```sql
SELECT
    DATE_TRUNC('month', created_date) AS cohort_month,
    COUNT(*) AS total_opps,
    SUM(CASE WHEN is_won THEN 1 ELSE 0 END) AS won_opps,
    SUM(CASE WHEN is_won THEN amount ELSE 0 END) AS won_value,
    ROUND(SUM(CASE WHEN is_won THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS win_rate_pct
FROM rev_ops_prod.gtm_core.fct_opportunity
WHERE created_date >= CURRENT_DATE - INTERVAL 12 MONTHS
    AND is_closed = TRUE
GROUP BY DATE_TRUNC('month', created_date)
ORDER BY cohort_month DESC;
```

## Joining with ClickHouse Data

To enrich Databricks accounts with HG install/spend data:

### Step 1: Export HG Company IDs from Databricks

```sql
-- Get accounts with HG IDs
SELECT DISTINCT
    hg_insights_hg_id_c AS company_id,
    name AS account_name,
    account_segment_c
FROM rev_ops_prod.gtm_raw.account
WHERE is_deleted = FALSE
    AND hg_insights_hg_id_c IS NOT NULL
    AND account_segment_c = 'Enterprise'  -- or your filter
;
```

Export this result to CSV.

### Step 2: Query ClickHouse with those company_ids

```python
# Use the clickhouse-hg skill to query install data
import clickhouse_connect
import os

# Company IDs from Databricks
company_ids = ['123', '456', '789']  # from CSV export

client = clickhouse_connect.get_client(
    host=os.getenv('CLICKHOUSE_HOST'),
    port=int(os.getenv('CLICKHOUSE_PORT', '8443')),
    username=os.getenv('CLICKHOUSE_USER'),
    password=os.getenv('CLICKHOUSE_PASSWORD'),
    database=os.getenv('CLICKHOUSE_DATABASE'),
    secure=True,
    settings={'readonly': 1}
)

# Get install counts for these companies
query = f"""
    SELECT
        company_id,
        COUNT(*) as install_count,
        COUNT(DISTINCT product_id) as unique_products
    FROM install_global
    WHERE company_id IN ({','.join(company_ids)})
    GROUP BY company_id
"""

result = client.query(query)
for row in result.result_rows:
    print(row)
```

### Step 3: Combine results

Join the results in your analysis tool (Excel, Python, etc.) on `company_id` / `hg_insights_hg_id_c`.

## Best Practices

### Query Performance

1. **Always filter on indexed columns** when possible (id, account_id, etc.)
2. **Use LIMIT** when exploring data
3. **Start with mart tables** - they're pre-aggregated
4. **Add WHERE clauses** to reduce data scanned
5. **Use date ranges** to limit time series data

### Data Quality

1. **Filter deleted records**: `WHERE is_deleted = FALSE`
2. **Check for NULL values** in important fields
3. **Validate counts** against known metrics
4. **Use DISTINCT** when counting unique values

### Development Workflow

1. **Start in web UI** - easier for exploration
2. **Test with LIMIT 10** first
3. **Expand to full dataset** once query is validated
4. **Save queries** for reuse
5. **Export results** to CSV for further analysis

## Getting Schema Information

### List all columns in a table

Use the CLI:
```bash
databricks tables get rev_ops_prod.gtm_core.dim_account -o json | jq '.columns[] | {name: .name, type: .type_text}'
```

Or use SQL:
```sql
DESCRIBE rev_ops_prod.gtm_core.dim_account;
```

### Count rows in a table

```sql
SELECT COUNT(*) FROM rev_ops_prod.gtm_core.dim_account;
```

### Sample data

```sql
SELECT *
FROM rev_ops_prod.gtm_core.dim_account
LIMIT 10;
```

## Exporting Results

### From Web UI
1. Run your query
2. Click "Download" button
3. Choose CSV or JSON format

### From CLI

The CLI primarily provides metadata - use the web UI or Python SDK for data export.

## Next Steps

- **Explore marts**: Start with `gtm_mart.*` tables for common metrics
- **Join tables**: Use `gtm_core.*` for custom analyses
- **Ask Claude**: With the databricks-hg skill, Claude can help write and execute queries
- **Contact data team**: Reach out to Elia Kemp for schema questions or new table requests
