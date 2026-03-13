# Mentions

Product and vendor mentions in content.

## mention_global (5.7M rows)

Global product mentions.

### Columns (18)

- `url_id` (Int128)
- `company_group_id` (Int128)
- `url_name` (String)
- `product_id` (Int32)
- `product_name` (String)
- `product_description` (String)
- `category_id_array` (Array(Int128))
- `category_leaf_code` (LowCardinality(String))
- `category_leaf_name` (LowCardinality(String))
- `category_leaf_tree` (Array(String))
- `attribute_id_array` (Array(Int16))
- `attribute_name_array` (Array(String))
- `first_verified_at` (Date)
- `last_verified_at` (Date)
- `mention_recency` (Int16)
- `intensity` (Int64)
- `location_counts` (Map(Int16, Int16))
- `is_platform_permissible` (Bool)

## mention_localized (6.8M rows)

Localized product mentions.

### Columns (20)

- `url_id` (Int128)
- `company_group_id` (Int128)
- `url_name` (String)
- `product_id` (Int32)
- `product_name` (String)
- `product_description` (String)
- `category_id_array` (Array(Int128))
- `category_leaf_code` (LowCardinality(String))
- `category_leaf_name` (LowCardinality(String))
- `category_leaf_tree` (Array(String))
- `attribute_id_array` (Array(Int16))
- `attribute_name_array` (Array(String))
- `country_code` (LowCardinality(String))
- `country_name` (LowCardinality(String))
- `first_verified_at` (Date)
- `last_verified_at` (Date)
- `mention_recency` (Int16)
- `intensity` (Int64)
- `location_counts` (Map(Int16, Int16))
- `is_platform_permissible` (Bool)

## mention_time_series_global (1.3B rows)

Historical mention data.

### Columns (8)

- `company_id` (Int128)
- `url_id` (Int128)
- `product_id` (Int32)
- `date_verified` (Date)
- `weighted_score` (Float32)
- `mention_recency` (Int16)
- `document_type_ids` (Array(Int16))
- `document_type_names` (Array(String))

## mention_time_series_localized (443.8M rows)

Historical localized mention data.

### Columns (9)

- `company_id` (Int128)
- `url_id` (Int128)
- `country_code` (LowCardinality(String))
- `product_id` (Int32)
- `date_verified` (Date)
- `weighted_score` (Float32)
- `mention_recency` (Int16)
- `document_type_ids` (Array(Int16))
- `document_type_names` (Array(String))

### Common Queries

```python
# Products mentioned by companies
client.query("""
    SELECT url_id, product_name, vendor_name, category_leaf_name
    FROM mention_global
    WHERE product_id = 12345
    LIMIT 1000
""")
```
