# Technology Installs

Product installation and usage data across companies.

## Table of Contents

- Core Install Tables
- Time Series Tables
- Intensity & Momentum Tables
- FAI Sites Tables
- Geographic Distribution

---

## Core Install Tables

### install_global (297.5M rows)

Global product installations - current state.

**Primary Keys**: `url_id`, `product_id`

#### Columns (32)

- `url_id` (Int128)
- `company_group_id` (Int128)
- `url_name` (String)
- `product_id` (Int32)
- `product_name` (String)
- `product_description` (String)
- `vendor_id` (Int32)
- `vendor_name` (String)
- `vendor_url` (String)
- `vendor_duns_number` (String)
- `vendor_company_id` (Int128)
- `vendor_stock_exchange` (LowCardinality(String))
- `vendor_stock_ticker` (String)
- `category_id_array` (Array(Int128))
- `category_leaf_code` (LowCardinality(String))
- `category_leaf_name` (LowCardinality(String))
- `category_leaf_tree` (Array(String))
- `attribute_id_array` (Array(Int16))
- `attribute_name_array` (Array(String))
- `first_verified_at` (Date)
- `last_verified_at` (Date)
- `install_age` (Int8)
- `install_age_months` (Int16)
- `install_recency` (Int16)
- `intensity` (Int64)
- `location_counts` (Map(Int16, Int16))
- `is_cloud_product` (Bool)
- `is_on_premise_product` (Bool)
- `is_mobile_product` (Bool)
- `fai_department_id_array` (Array(Int128))
- `fai_role_id_array` (Array(Int128))
- `is_platform_permissible` (Bool)

### install_localized (315.9M rows)

Localized product installations by country.

**Primary Keys**: `url_id`, `product_id`, `country_code`

#### Key Columns

Same as `install_global` plus:
- `country_code` (LowCardinality(String))
- `country_name` (LowCardinality(String))

---

## Time Series Tables

### install_time_series_global (27.8B rows)

Historical install data - largest table in database.

**Primary Keys**: `url_id`, `product_id`, `date_verified`

#### Columns (8)

- `company_id` (Int128)
- `url_id` (Int128)
- `product_id` (Int32)
- `date_verified` (Date)
- `weighted_score` (Float32)
- `install_recency` (Int16)
- `document_type_ids` (Array(Int16))
- `document_type_names` (Array(String))

### install_time_series_localized (12.6B rows)

Historical localized install data.

**Primary Keys**: `url_id`, `product_id`, `country_code`, `date_verified`

#### Columns (9)

- `company_id` (Int128)
- `url_id` (Int128)
- `country_code` (LowCardinality(String))
- `product_id` (Int32)
- `date_verified` (Date)
- `weighted_score` (Float32)
- `install_recency` (Int16)
- `document_type_ids` (Array(Int16))
- `document_type_names` (Array(String))

---

## Intensity & Momentum Tables

### install_intensity_by_month_global (4.0B rows)

Monthly intensity metrics.

#### Columns (6)

- `url_id` (Int128)
- `product_id` (Int32)
- `product_name` (String)
- `date` (Date)
- `intensity` (Int64)
- `is_platform_permissible` (Bool)

### install_intensity_momentum_global (99.9M rows)

Install momentum indicators.

#### Columns (6)

- `url_id` (Int128)
- `product_id` (Int32)
- `product_name` (String)
- `vendor_url` (String)
- `intensity_momentum` (Int64)
- `is_platform_permissible` (Bool)

### install_intensity_trending_global (79.4M rows)

Trending product installations.

#### Columns (6)

- `url_id` (Int128)
- `product_id` (Int32)
- `product_name` (String)
- `vendor_url` (String)
- `intensity_trending` (Int64)
- `is_platform_permissible` (Bool)

*Note: Each intensity table has a `_localized` variant with `country_code` added.*

---

## FAI Sites Tables

Functional Area of Interest (FAI) data with role and area breakdowns.

### fai_sites (129.2M rows)

Complete FAI data - all products, areas, and roles.

**Primary Keys**: `url_id`, `product_id`, `area_id`, `role_id`

#### Key Columns

- `url_id`, `product_id`, `vendor_id`, `vendor_name`
- `area_id`, `area_name`, `area_model` - Functional area (IT, Engineering, Marketing, etc.)
- `role_id`, `role_name`, `role_model` - Job role
- `is_decision_maker`, `is_influencer` - Boolean flags
- `area_signal_strength` - Signal strength in area (Float32)
- `role_signal_strength` - Signal strength in role (Float32)
- `area_signal_strength__*` - 17 area-specific columns (Int16)

### fai_sites_top_10_by_area (64.7M rows)

Top 10 products by functional area.

Same schema as `fai_sites`, filtered for top products.

### fai_sites_top_10_by_roles (82.8M rows)

Top 10 products by role.

Same schema as `fai_sites`, filtered for top products.

### fai_sites_top_20_by_area_and_roles (147.5M rows)

Top 20 products by area AND role.

Same schema as `fai_sites`, filtered for top products.

---

## Geographic Distribution

### install_locations (540.4M rows)

Geographic distribution of installs.

**Primary Keys**: `url_id`, `product_id`, `country_code`, `state_id`, `city_name`

#### Columns (10)

- `url_id` (Int128)
- `product_id` (Int32)
- `region_name` (LowCardinality(String))
- `country_code` (LowCardinality(String))
- `country_name` (LowCardinality(String))
- `state_id` (Int128)
- `state_name` (String)
- `city_name` (String)
- `install_recency` (Int16)
- `is_platform_permissible` (Bool)

---

## Common Queries

```python
# Products installed at a company
client.query("""
    SELECT product_name, vendor_name, category_leaf_name, install_recency
    FROM install_global
    WHERE url_id = 123456789
    ORDER BY install_recency ASC
    LIMIT 100
""")

# Install trends over time
client.query("""
    SELECT date_verified, count(*) as installs
    FROM install_time_series_global
    WHERE product_id = 12345
      AND date_verified >= '2024-01-01'
    GROUP BY date_verified
    ORDER BY date_verified
""")

# FAI by functional area
client.query("""
    SELECT area_name, product_name, area_signal_strength
    FROM fai_sites_top_10_by_area
    WHERE url_id = 123456789
      AND area_name = 'Engineering'
    ORDER BY area_signal_strength DESC
    LIMIT 50
""")
```
