---
name: clickhouse-hg
description: Query and analyze data from the internal HG Insights ClickHouse data warehouse (hg_warehouse database). Use when the user asks about company data, vendor analysis, technology installs, spend analysis, contracts, locations, or any analytics queries on internal HG data. Always operates in READ-ONLY mode.
allowed-tools: Read, Bash, Grep, Glob
---

# ClickHouse HG Data Warehouse

Query HG Insights internal data in **READ-ONLY mode**.

## Connection

Credentials in environment variables (set in `~/.zshrc`):
- `CLICKHOUSE_HOST` - olympus.hgdata-dev.info
- `CLICKHOUSE_PORT` - 8443
- `CLICKHOUSE_DATABASE` - hg_warehouse
- `CLICKHOUSE_USER` - samlevan
- `CLICKHOUSE_PASSWORD` - (stored in env)

## Important: Read-Only

Connection enforces `readonly: 1`. Cannot CREATE, DROP, ALTER, INSERT, UPDATE, or DELETE.

## Quick Start

```python
import clickhouse_connect
import os

client = clickhouse_connect.get_client(
    host=os.getenv('CLICKHOUSE_HOST'),
    port=int(os.getenv('CLICKHOUSE_PORT', '8443')),
    username=os.getenv('CLICKHOUSE_USER'),
    password=os.getenv('CLICKHOUSE_PASSWORD'),
    database=os.getenv('CLICKHOUSE_DATABASE'),
    secure=True,
    settings={'readonly': 1}
)

result = client.query("SELECT * FROM company_locations LIMIT 10")
print(result.column_names)
for row in result.result_rows:
    print(row)

client.close()
```

## Table Organization

**33 tables organized by domain**. See reference files for complete schemas:

### Company Firmographics
→ [reference/company.md](reference/company.md)
- `company_locations` (23.3M rows) - Company firmographic data, locations, revenue, employees, industry

### Technology Installs
→ [reference/installs.md](reference/installs.md)
- `install_global` (297.5M rows) - Global product installations
- `install_localized` (315.9M rows) - Localized product installations
- `install_time_series_global` (27.8B rows) - Historical install data
- `install_time_series_localized` (12.6B rows) - Historical localized installs
- `install_intensity_by_month_global` (4.0B rows) - Monthly intensity metrics
- `install_intensity_by_month_localized` (4.1B rows) - Monthly localized intensity
- `install_intensity_momentum_global` (99.9M rows) - Momentum metrics
- `install_intensity_momentum_localized` (100.4M rows) - Localized momentum
- `install_intensity_trending_global` (79.4M rows) - Trending metrics
- `install_intensity_trending_localized` (79.6M rows) - Localized trending
- `install_locations` (540.4M rows) - Geographic install distribution
- `fai_sites` (129.2M rows) - Full FAI site data
- `fai_sites_top_10_by_area` (64.7M rows) - Top 10 by functional area
- `fai_sites_top_10_by_roles` (82.8M rows) - Top 10 by role
- `fai_sites_top_20_by_area_and_roles` (147.5M rows) - Top 20 combined

### Spend Analysis
→ [reference/spend.md](reference/spend.md)
- `company_spend` (90.4M rows) - Current spend by category
- `company_spend_legacy` (89.7M rows) - Legacy spend data
- `spend_absolute` (23.3M rows) - Absolute spend by IT category (157 columns)
- `spend_absolute_legacy` (23.3M rows) - Legacy absolute spend
- `spend_relative` (23.3M rows) - Relative spend metrics
- `spend_relative_legacy` (23.3M rows) - Legacy relative spend

### Intent Signals
→ [reference/intent.md](reference/intent.md)
- `intent_global` (7.8B rows) - Global intent signals
- `intent_legacy` (5.8B rows) - Legacy intent data

### Mentions
→ [reference/mentions.md](reference/mentions.md)
- `mention_global` (5.7M rows) - Global product mentions
- `mention_localized` (6.8M rows) - Localized mentions
- `mention_time_series_global` (1.3B rows) - Historical mentions
- `mention_time_series_localized` (443.8M rows) - Historical localized mentions

### Contracts
→ [reference/contracts.md](reference/contracts.md)
- `contracts` (88.9K rows) - Contract details

### Cloud & AI Maturity
→ [reference/cloud_ai.md](reference/cloud_ai.md)
- `cloud_maturity_global` (22.8M rows) - Global cloud maturity metrics
- `cloud_maturity_localized` (20.0M rows) - Localized cloud maturity
- `generative_ai` (2.5M rows) - AI maturity scores

### Vendor Analysis
→ [reference/vendors.md](reference/vendors.md)
- Get complete list of technology vendors tracked by HG (~10,300 vendors)
- Includes firmographic data: employees, revenue, location, industry
- Uses URL-only matching with argMax to select largest entity when multiple records exist
- See [vendor-analysis-findings.md](reference/vendor-analysis-findings.md) for rationale

### Legacy
- `legacy_company_firmos` (11.2M rows) - Deprecated firmographics

## Common Patterns

### Explore Schema
```python
# List tables
result = client.query("SHOW TABLES")

# View structure
result = client.query("DESCRIBE company_locations")

# Count records
result = client.query("SELECT count(*) FROM company_locations")
```

### Filter & Aggregate
```python
# Top countries by company count
result = client.query("""
    SELECT country_name, count(*) as cnt
    FROM company_locations
    WHERE country_name != ''
    GROUP BY country_name
    ORDER BY cnt DESC
    LIMIT 10
""")
```

### Join Tables
```python
# Companies with spend data
result = client.query("""
    SELECT
        l.name,
        l.revenue_range,
        s.category_name,
        s.absolute_spend
    FROM company_locations l
    LEFT JOIN company_spend s ON l.company_id = s.company_id
    WHERE l.country_code = 'US'
    LIMIT 100
""")
```

### Time Series Analysis
```python
# Install trends over time
result = client.query("""
    SELECT
        date_verified,
        count(*) as daily_installs
    FROM install_time_series_global
    WHERE product_id = 12345
      AND date_verified >= '2024-01-01'
    GROUP BY date_verified
    ORDER BY date_verified
""")
```

## Query Tips

1. **Always use LIMIT** - Tables can be very large (up to 27B rows)
2. **Filter early** - Use WHERE clauses to reduce data scanned
3. **Check row counts first** - `SELECT count(*) FROM table_name`
4. **Use appropriate table** - Choose `_global` vs `_localized` based on need
5. **Date ranges** - Time series tables benefit from date filtering
6. **Join on IDs** - Use `company_id`, `url_id`, `product_id` for joins

## Running Queries

Use `uv run --with clickhouse-connect`:

```bash
uv run --with clickhouse-connect python3 -c "
import clickhouse_connect
import os

client = clickhouse_connect.get_client(
    host=os.getenv('CLICKHOUSE_HOST'),
    port=int(os.getenv('CLICKHOUSE_PORT', '8443')),
    username=os.getenv('CLICKHOUSE_USER'),
    password=os.getenv('CLICKHOUSE_PASSWORD'),
    database=os.getenv('CLICKHOUSE_DATABASE'),
    secure=True,
    settings={'readonly': 1}
)

result = client.query('YOUR_QUERY_HERE')
print(result.column_names)
for row in result.result_rows:
    print(row)

client.close()
"
```

## Troubleshooting

**Connection fails**:
- Verify env vars: `echo $CLICKHOUSE_HOST`
- Source shell config: `source ~/.zshrc`

**Query too slow**:
- Add LIMIT clause
- Filter with WHERE conditions early
- Check table size first

**Permission denied**:
- Only SELECT statements allowed
- Verify `readonly: 1` is set
