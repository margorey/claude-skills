# Executing SQL Queries via Databricks CLI

Complete guide for running SQL queries programmatically using the Databricks CLI.

## Prerequisites

- Databricks CLI installed and authenticated (see [SETUP.md](SETUP.md))
- At least one SQL warehouse available
- `DATABRICKS_CONFIG_PROFILE` environment variable set

## Quick Start

### 1. Find Your Warehouse ID

```bash
databricks warehouses list
```

Output shows available warehouses:
```
ID                Name                          Size      State
04baa17dc9cb9ee6  Serverless Starter Warehouse  Small     STOPPED
2abf2b7df965ba2c  cheapest-general-purpose      2X-Small  STOPPED
```

Copy the ID of the warehouse you want to use.

### 2. Execute a Simple Query

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account",
  "wait_timeout": "30s"
}'
```

### 3. Extract Results with jq

```bash
# Get just the data array
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT name, industry FROM rev_ops_prod.gtm_raw.account LIMIT 5",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array'

# Format as table
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT name, industry FROM rev_ops_prod.gtm_raw.account LIMIT 5",
  "wait_timeout": "30s"
}' | jq -r '["NAME","INDUSTRY"], (.result.data_array[] | map(. // "")) | @tsv' | column -t -s $'\t'
```

## Handling SQL String Escaping

**The Challenge**: JSON requires escaping, and SQL strings use single quotes.

**Solution**: Use `'\''` to escape single quotes in SQL within JSON:

```bash
# Wrong - will fail
"statement": "SELECT * FROM table WHERE type = 'Customer'"

# Correct - escapes the single quote
"statement": "SELECT * FROM table WHERE type = '\''Customer'\''"
```

**How it works:**
- `'` ends the bash string
- `\'` is an escaped single quote
- `'` starts the bash string again
- Result: A literal `'` in the JSON

## Response Structure

The API returns JSON with this structure:

```json
{
  "manifest": {
    "schema": {
      "columns": [
        {"name": "column1", "type_text": "STRING"},
        {"name": "column2", "type_text": "BIGINT"}
      ]
    },
    "total_row_count": 100
  },
  "result": {
    "data_array": [
      ["value1", "value2"],
      ["value3", "value4"]
    ]
  },
  "status": {
    "state": "SUCCEEDED"
  }
}
```

**Key paths:**
- Column names: `.manifest.schema.columns[].name`
- Column types: `.manifest.schema.columns[].type_text`
- Row count: `.manifest.total_row_count`
- Data: `.result.data_array[]`
- Status: `.status.state`

## Common Patterns

### Get Row Count

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT COUNT(*) as count FROM rev_ops_prod.gtm_raw.account",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array[0][0]'
```

### Get Distinct Values

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT DISTINCT type FROM rev_ops_prod.gtm_raw.account WHERE type IS NOT NULL ORDER BY type",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array[] | .[0]'
```

### Format as CSV

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT name, industry, segment_c FROM rev_ops_prod.gtm_raw.account LIMIT 10",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array[] | @csv'
```

### Save to File

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT * FROM rev_ops_prod.gtm_mart.mart_pipeline_health",
  "wait_timeout": "30s"
}' | jq -r '.result.data_array[] | @csv' > pipeline_health.csv
```

## Advanced Usage

### Multi-line SQL

Use heredoc for complex queries:

```bash
databricks api post /api/2.0/sql/statements --json "$(cat <<'EOF'
{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT
    account_segment_c AS segment,
    COUNT(*) AS account_count,
    AVG(annual_revenue) AS avg_revenue
  FROM rev_ops_prod.gtm_raw.account
  WHERE is_deleted = FALSE
  GROUP BY account_segment_c
  ORDER BY account_count DESC",
  "wait_timeout": "30s"
}
EOF
)"
```

### Parameterized Queries

Use bash variables:

```bash
WAREHOUSE_ID="2abf2b7df965ba2c"
ACCOUNT_TYPE="Customer"

databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "'$WAREHOUSE_ID'",
  "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account WHERE type = '\'''"$ACCOUNT_TYPE"''\''",
  "wait_timeout": "30s"
}'
```

### Handle Long-Running Queries

Increase timeout for complex queries:

```bash
databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT * FROM rev_ops_prod.gtm_core.fct_opportunity_stage_history",
  "wait_timeout": "300s"
}'
```

## Error Handling

### Check Query Status

```bash
RESULT=$(databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account",
  "wait_timeout": "30s"
}')

# Check if successful
echo "$RESULT" | jq -r '.status.state'
# Output: SUCCEEDED, FAILED, or RUNNING
```

### Handle Errors

```bash
RESULT=$(databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "2abf2b7df965ba2c",
  "statement": "SELECT * FROM invalid_table",
  "wait_timeout": "30s"
}')

# Check for errors
if echo "$RESULT" | jq -e '.error' > /dev/null; then
  echo "Query failed:"
  echo "$RESULT" | jq -r '.error.message'
else
  echo "Query succeeded"
  echo "$RESULT" | jq -r '.result.data_array'
fi
```

## Performance Tips

1. **Use LIMIT** for large tables:
   ```sql
   SELECT * FROM large_table LIMIT 100
   ```

2. **Filter early** with WHERE clauses:
   ```sql
   SELECT * FROM table WHERE date > '2024-01-01' LIMIT 1000
   ```

3. **Use smaller warehouses** for simple queries:
   - Small queries: 2X-Small or X-Small warehouse
   - Complex analytics: Small or Medium warehouse

4. **Check row count first**:
   ```bash
   # Before running SELECT *
   databricks api post /api/2.0/sql/statements --json '{
     "warehouse_id": "2abf2b7df965ba2c",
     "statement": "SELECT COUNT(*) FROM rev_ops_prod.gtm_raw.account",
     "wait_timeout": "30s"
   }'
   ```

## Troubleshooting

### "Warehouse is STOPPED"

Start the warehouse first:

```bash
databricks warehouses start WAREHOUSE_ID
```

Or use a serverless warehouse (starts automatically).

### "Query timeout"

Increase `wait_timeout`:

```bash
"wait_timeout": "300s"  # 5 minutes instead of 30 seconds
```

### "Invalid SQL"

Test your SQL in the web UI first, then transfer to CLI.

### JSON Parsing Errors

Ensure proper escaping:
- Use `'\''` for single quotes in SQL
- Use `\"` for double quotes in JSON strings
- Use heredoc for complex queries

## Complete Example

```bash
#!/bin/bash

# Configuration
WAREHOUSE_ID="2abf2b7df965ba2c"

# Execute query
RESULT=$(databricks api post /api/2.0/sql/statements --json '{
  "warehouse_id": "'$WAREHOUSE_ID'",
  "statement": "SELECT
    type,
    COUNT(*) as count,
    AVG(annual_revenue) as avg_revenue
  FROM rev_ops_prod.gtm_raw.account
  WHERE is_deleted = FALSE
  GROUP BY type
  ORDER BY count DESC",
  "wait_timeout": "30s"
}')

# Check status
STATUS=$(echo "$RESULT" | jq -r '.status.state')

if [ "$STATUS" = "SUCCEEDED" ]; then
  echo "Account Types Summary:"
  echo "$RESULT" | jq -r '["TYPE","COUNT","AVG_REVENUE"], (.result.data_array[] | map(. // "")) | @tsv' | column -t -s $'\t'
else
  echo "Query failed with status: $STATUS"
  echo "$RESULT" | jq -r '.error.message'
fi
```

## Next Steps

- See [QUERY_EXAMPLES.md](QUERY_EXAMPLES.md) for SQL query patterns
- See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues
- Web UI: https://hginsights-rev-ops-prod.cloud.databricks.com for interactive querying
