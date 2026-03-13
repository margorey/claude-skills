# Intent Signals

Buyer intent data from web activity and content consumption.

## intent_global (7.8B rows)

Global intent signals by topic.

**Primary Keys**: `url_id`, `topic_id`

### Columns (32)

- `url_id` (Int128)
- `url` (String)
- `intent_signal_url` (String)
- `topic_id` (Int128)
- `score` (Int64)
- `level` (LowCardinality(String))
- `last_seen_at` (Date)
- `region` (LowCardinality(String))
- `country_code` (LowCardinality(String))
- `state_id` (Int128)
- `type_id` (Int128)
- `is_platform_permissible` (Bool)
- `buyers_journey_name` (LowCardinality(String))
- `context_aggregate_context_ids` (Array(Int128))
- `context_type_names` (Array(LowCardinality(String)))
- `context_type_ids` (Array(Int128))
- `city_names` (Array(LowCardinality(String)))
- `location_score` (Int8)
- `country_name` (LowCardinality(String))
- `state_name` (LowCardinality(String))
- `trend` (Float32)
- `topic_display_name` (String)
- `is_tech_topic` (Bool)
- `intent_context_dispositions` (Array(String))
- `vendor_names` (Array(String))
- `vendor_ids` (Array(Int32))
- `product_names` (Array(String))
- `product_ids` (Array(Int32))
- `intent_context_id_array` (Array(Int128))
- `intent_context_type_id_array` (Array(Int128))
- `intent_context_type_name_array` (Array(LowCardinality(String)))
- `intent_context_product_name_array` (Array(String))

## intent_legacy (5.8B rows)

Legacy intent data format.

### Columns (30)

- `company_name` (LowCardinality(String))
- `url` (String)
- `intent_signal_url` (String)
- `country_code` (LowCardinality(String))
- `state_name` (LowCardinality(String))
- `city_name` (LowCardinality(String))
- `revenue_range` (String)
- `dim_revenue_range` (Int8)
- `employee_range` (String)
- `dim_employee_range` (Int8)
- `industry` (String)
- `product_category_name` (String)
- `product_parent_category_name` (String)
- `product_name` (String)
- `product_id` (Int32)
- `intent_topic` (String)
- `topic_id` (Int128)
- `vendor_name` (String)
- `vendor_id` (Int32)
- `score` (Int64)
- `level` (LowCardinality(String))
- `intent_location_score` (Int8)
- `intent_buyer_journey` (LowCardinality(String))
- `last_seen_at` (Date)
- `intent_city` (LowCardinality(String))
- `intent_state` (LowCardinality(String))
- `intent_country` (LowCardinality(String))
- `intent_context_disposition` (String)
- `intent_context` (LowCardinality(String))
- `trend` (Float32)

### Common Queries

```python
# High intent signals for topic
client.query("""
    SELECT url_id, topic_id, score, level, last_seen_at
    FROM intent_global
    WHERE topic_id = 12345
      AND level = 'High'
      AND last_seen_at >= '2024-01-01'
    ORDER BY score DESC
    LIMIT 1000
""")
```
