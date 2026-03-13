# Cloud & AI Maturity

## cloud_maturity_global (22.8M rows)

Global cloud adoption metrics.

### Columns (14)

- `url_id` (Int128)
- `full_tech_stack_range_id` (Int128)
- `new_services_range_id` (Int128)
- `is_platform_permissible` (Bool)
- `count_current_products_used` (Int16)
- `count_current_products_used_cloud` (Int16)
- `percent_current_products_used_cloud` (Int8)
- `count_new_products_used` (Int16)
- `count_new_products_used_cloud` (Int16)
- `percent_new_products_used_cloud` (Int8)
- `percent_change` (Int8)
- `count_aws` (Int16)
- `count_azure` (Int16)
- `count_gcp` (Int16)

## cloud_maturity_localized (20.0M rows)

Country-specific cloud adoption metrics.

### Columns (15)

- `url_id` (Int128)
- `country_code` (LowCardinality(String))
- `full_tech_stack_range_id` (Int128)
- `new_services_range_id` (Int128)
- `is_platform_permissible` (Bool)
- `count_current_products_used` (Int16)
- `count_current_products_used_cloud` (Int16)
- `percent_current_products_used_cloud` (Int8)
- `count_new_products_used` (Int16)
- `count_new_products_used_cloud` (Int16)
- `percent_new_products_used_cloud` (Int8)
- `percent_change` (Int8)
- `count_aws` (Int16)
- `count_azure` (Int16)
- `count_gcp` (Int16)

## generative_ai (2.5M rows)

AI maturity and adoption scores.

### Columns (14)

- `url_id` (Int128)
- `ai_product_use` (Bool)
- `data_maturity_score` (Float64)
- `data_maturity_level` (String)
- `ai_maturity_6m_delta` (Float64)
- `ai_maturity_score` (Float64)
- `company_rank` (Int32)
- `cloud_centricity` (String)
- `gcp_intensity` (Int16)
- `aws_intensity` (Int16)
- `azure_intensity` (Int16)
- `genai_intent_score` (Int32)
- `company_group_id` (Int128)
- `is_platform_permissible` (Bool)

### Common Queries

```python
# Top companies by AI maturity
client.query("""
    SELECT url_id, ai_maturity_score, ai_maturity_level, cloud_centricity
    FROM generative_ai
    WHERE ai_product_use = true
    ORDER BY ai_maturity_score DESC
    LIMIT 100
""")
```
