# Spend Analysis

IT spending data by category and geography.

## company_spend (90.4M rows)

Current spend estimates by IT category.

**Primary Keys**: `company_id`, `category_id`

### Columns (16)

- `company_id` (Int128)
- `global_hq_id` (Int128)
- `category_id` (Int128)
- `category_name` (LowCardinality(String))
- `category_description` (LowCardinality(String))
- `category_name_tree` (Array(LowCardinality(String)))
- `category_parent_id` (Int128)
- `country_code` (LowCardinality(String))
- `country_name` (LowCardinality(String))
- `region` (LowCardinality(String))
- `absolute_spend` (Int64)
- `relative_spend` (Int64)
- `is_platform_permissible` (Bool)
- `naics_top_level_parent_id` (Int128)
- `naics_top_level_parent_code` (LowCardinality(String))
- `naics_top_level_parent_name` (LowCardinality(String))

## spend_absolute (23.3M rows)

Absolute IT budget breakdowns across 157 categories.

**Primary Key**: `company_id`

### Key Columns

- `company_id` (Int128)
- `it_budget_total` (Int64) - Total IT budget
- `it_budget_ext_total` (Int64) - External IT spend
- `it_budget_int_total` (Int64) - Internal IT spend
- `it_budget_sw_total` (Int64) - Software spend
- `it_budget_hw_total` (Int64) - Hardware spend
- `it_budget_ser_total` (Int64) - Services spend
- ... and 150 more category-specific columns

## spend_relative (23.3M rows)

Relative IT spend metrics (percentages, ratios).

Same structure as `spend_absolute` but with relative values.


### Common Queries

```python
# Top spending categories
client.query("""
    SELECT category_name, sum(absolute_spend) as total
    FROM company_spend
    WHERE country_code = 'US'
    GROUP BY category_name
    ORDER BY total DESC
    LIMIT 20
""")

# Company total IT budget
client.query("""
    SELECT company_id, it_budget_total, it_budget_sw_total, it_budget_hw_total
    FROM spend_absolute
    WHERE it_budget_total > 10000000
    LIMIT 100
""")
```
