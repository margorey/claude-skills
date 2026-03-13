# Contracts

## contracts (88.9K rows)

Vendor-customer contract details.

**Primary Keys**: `contract_id`, `contract_uuid`

### Columns (35)

- `company_id` (Int128)
- `customer_id` (Int128)
- `customer_name` (String)
- `customer_duns_number` (FixedString(9))
- `contract_id` (String)
- `contract_uuid` (UUID)
- `announcement_date` (Date)
- `start_date` (Date)
- `end_date` (Date)
- `active_status` (LowCardinality(String))
- `contract_term_months` (Int16)
- `headline` (String)
- `description` (String)
- `total_deal_value` (Int64)
- `primary_vendor_id` (Int128)
- `primary_vendor_name` (LowCardinality(String))
- `geographical_scope_country_name` (LowCardinality(String))
- `signing_country_name` (LowCardinality(String))
- `customer_driver_name` (LowCardinality(String))
- `performance_criteria_name_array` (Array(LowCardinality(String)))
- `pricing_structure_name` (LowCardinality(String))
- `contract_structure_name` (LowCardinality(String))
- `has_larger_contract` (Bool)
- `contract_event_name` (LowCardinality(String))
- `bid_process_name` (LowCardinality(String))
- `service_line_value` (Int64)
- `vendor_hg_id` (Int128)
- `vendor_role` (LowCardinality(String))
- `percent` (Float32)
- `delivery_type` (LowCardinality(String))
- `vendor_id` (String)
- `vendor_duns_number` (FixedString(9))
- `vendor_name` (String)
- `category_parent_name` (String)
- `category_name_array` (Array(LowCardinality(String)))

### Common Queries

```python
# Active contracts by vendor
client.query("""
    SELECT primary_vendor_name, count(*) as contract_count, sum(total_deal_value) as total_value
    FROM contracts
    WHERE active_status = 'Active'
    GROUP BY primary_vendor_name
    ORDER BY total_value DESC
    LIMIT 50
""")
```
