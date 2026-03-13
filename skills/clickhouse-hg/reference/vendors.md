# Vendor Analysis

Get the complete list of technology vendors tracked by HG Insights with firmographic data.

## Contents
- [Overview](#overview) - Vendor tracking basics and URL matching
- [Complete Vendor List Query](#complete-vendor-list-query) - Full SQL query with argMax selection
- [Results](#results) - Expected data quality and coverage
- [Python Example](#python-example) - Complete working code
- [Common Filters](#common-filters) - Filter by location, size, industry, revenue
- [Key Fields](#key-fields) - Available columns and data quality

## Overview

HG tracks **~10,700 technology vendors** using data from the `install_global` table. Vendor firmographic data (employees, revenue, location, industry) comes from joining with `company_locations` table.

**Important**: Vendors are matched to company data using **URL matching only**. When multiple company records exist for the same domain, `argMax()` selects the record with the most employees (the primary/largest entity).

**Why URL-only matching?** The `vendor_company_id` field in `install_global` can point to incorrect company records (e.g., subsidiaries instead of main entities). URL matching with argMax ensures consistent selection of the largest entity. See [vendor-analysis-findings.md](vendor-analysis-findings.md) for details.

## Complete Vendor List Query

This query uses URL matching with argMax to select the largest entity when multiple records exist:

```sql
WITH vendor_base AS (
    SELECT DISTINCT
        vendor_id,
        vendor_name,
        vendor_url
    FROM install_global
    WHERE vendor_name <> ''
      AND vendor_url <> ''
)
SELECT
    v.vendor_id,
    v.vendor_name,
    v.vendor_url,
    argMax(c.company_id, c.employees_min) as company_id,
    argMax(c.employees_min, c.employees_min) as employees_min,
    argMax(c.employees_max, c.employees_min) as employees_max,
    argMax(c.employees_range, c.employees_min) as employees_range,
    argMax(c.city_name, c.employees_min) as city_name,
    argMax(c.state_name, c.employees_min) as state_name,
    argMax(c.country_name, c.employees_min) as country_name,
    argMax(c.revenue_min, c.employees_min) as revenue_min,
    argMax(c.revenue_max, c.employees_min) as revenue_max,
    argMax(c.revenue_range, c.employees_min) as revenue_range,
    argMax(c.industry, c.employees_min) as industry
FROM vendor_base v
INNER JOIN company_locations c ON v.vendor_url = c.url_normalized
GROUP BY v.vendor_id, v.vendor_name, v.vendor_url
ORDER BY v.vendor_name
```

## Results

- **Total vendors**: ~10,500
- **With employee data**: ~10,300 (98.4%)
- **With location data**: ~10,500 (99.8%)
- **With revenue data**: ~10,400 (99.1%)
- **Match rate**: ~100% (vendors without URLs are excluded)

## Python Example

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

query = """
WITH vendor_base AS (
    SELECT DISTINCT
        vendor_id,
        vendor_name,
        vendor_url
    FROM install_global
    WHERE vendor_name <> ''
      AND vendor_url <> ''
)
SELECT
    v.vendor_id,
    v.vendor_name,
    v.vendor_url,
    argMax(c.employees_min, c.employees_min) as employees_min,
    argMax(c.employees_max, c.employees_min) as employees_max,
    argMax(c.employees_range, c.employees_min) as employees_range,
    argMax(c.city_name, c.employees_min) as city_name,
    argMax(c.state_name, c.employees_min) as state_name,
    argMax(c.country_name, c.employees_min) as country_name,
    argMax(c.revenue_min, c.employees_min) as revenue_min,
    argMax(c.revenue_max, c.employees_min) as revenue_max,
    argMax(c.revenue_range, c.employees_min) as revenue_range,
    argMax(c.industry, c.employees_min) as industry
FROM vendor_base v
INNER JOIN company_locations c ON v.vendor_url = c.url_normalized
GROUP BY v.vendor_id, v.vendor_name, v.vendor_url
ORDER BY v.vendor_name
"""

result = client.query(query)
print(f'Total vendors: {len(result.result_rows):,}')

for row in result.result_rows[:10]:
    print(f"{row[1]} | {row[2]} | {row[5]} employees | {row[8]}")

client.close()
```

## Common Filters

### US-based vendors only
```sql
WHERE country_name = 'United States of America (the)'
```

### Enterprise vendors (1000+ employees)
```sql
WHERE employees_min >= 1000
```

### By industry
```sql
WHERE industry = 'Computer and Electronic Product Manufacturing'
```

### By revenue range
```sql
WHERE revenue_min >= 100000000  -- $100M+
```

## Key Fields

| Field | Description | Data Quality |
|-------|-------------|--------------|
| `vendor_id` | Unique vendor identifier | 100% |
| `vendor_name` | Vendor company name | 100% |
| `vendor_url` | Vendor website domain | 100% (vendors without URLs are excluded) |
| `company_id` | Matched company ID (largest entity) | 100% |
| `employees_min/max` | Employee count range | 98.4% |
| `employees_range` | Human-readable employee range | 98.4% |
| `city_name` | City location | 99.8% |
| `state_name` | State/province | 99.8% |
| `country_name` | Country | 99.8% |
| `revenue_min/max` | Revenue range in USD | 99.1% |
| `revenue_range` | Human-readable revenue range | 99.1% |
| `industry` | Primary industry classification | 99% |

## Notes

- When multiple company records exist for a domain, `argMax()` selects the record with the most employees (the primary/largest entity)
- This ensures consistent selection of main entities over subsidiaries or outdated records
- Vendors without URLs in `install_global` are excluded from results (~200 vendors)
- See [vendor-analysis-findings.md](vendor-analysis-findings.md) for details on why URL-only matching is used
