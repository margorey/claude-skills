# Displacement Analysis APIs

## Contents
- Displacing (Same Category) - products that came before
- Displacing (Specific) - compare specific competitors that came before
- Displaced By (Same Category) - products that came after
- Displaced By (Specific) - compare specific competitors that came after
- Use Cases and Examples

## Overview

Analyze which products typically come before or after a target product in company adoption patterns.

**Base path:** `/api/v1/competitors/displacement`

## GET /competitors/displacement/displacing/same-category

Find same-category products that typically come **before** the target product.

**Shows:** Direct competitors being displaced when companies adopt the target product.

**Parameters:**
- `product_id` (query, required): Target product ID to analyze
- `min_companies` (query): Minimum companies for statistical significance (1-1000, default: 50)
- `limit` (query): Maximum results (1-100, default: 20)

**Response:**
```json
{
  "success": true,
  "total_results": 8,
  "results": [
    {
      "product_id": 931,
      "product_name": "Oracle CRM",
      "vendor_name": "Oracle",
      "category": "Customer Relationship Management",
      "companies_count": 450,
      "displacement_rate": 0.35,
      "avg_time_before_months": 18
    }
  ]
}
```

**Example:**
```bash
# What CRM products do companies use before adopting Salesforce?
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/displacement/displacing/same-category?product_id=22&min_companies=50&limit=20" \
  -H "x-api-key: YOUR_KEY"
```

## GET /competitors/displacement/displacing/specific

Analyze how specific competitor products compare in displacement timing against the target.

**Shows:** Which specified competitors typically come before the target product.

**Parameters:**
- `product_id` (query, required): Target product ID (e.g., 22 for Salesforce CRM)
- `competitor_ids` (query, required): List of competitor product IDs to analyze
- `min_companies` (query): Minimum companies for significance (1-1000, default: 50)
- `limit` (query): Maximum results (1-100, default: 20)

**Response:**
```json
{
  "success": true,
  "total_results": 3,
  "results": [
    {
      "product_id": 32164,
      "product_name": "HubSpot CRM",
      "companies_count": 320,
      "displacement_rate": 0.28,
      "avg_time_before_months": 12
    },
    {
      "product_id": 931,
      "product_name": "Oracle CRM",
      "companies_count": 450,
      "displacement_rate": 0.35,
      "avg_time_before_months": 18
    }
  ]
}
```

**Example:**
```bash
# Compare specific competitors: HubSpot (32164), Oracle (931), Zoho (4988)
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/displacement/displacing/specific?product_id=22&competitor_ids=32164&competitor_ids=931&competitor_ids=4988&min_companies=50" \
  -H "x-api-key: YOUR_KEY"
```

## GET /competitors/displacement/displaced-by/same-category

Find same-category products that typically come **after** the target product.

**Shows:** Direct competitors winning against the target when companies switch.

**Parameters:**
- `product_id` (query, required): Target product ID
- `min_companies` (query): Minimum companies for significance (1-1000, default: 50)
- `limit` (query): Maximum results (1-100, default: 20)

**Example:**
```bash
# What CRM products do companies adopt after using Salesforce?
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/displacement/displaced-by/same-category?product_id=22&min_companies=50&limit=20" \
  -H "x-api-key: YOUR_KEY"
```

## GET /competitors/displacement/displaced-by/specific

Analyze how the target product performs against specific competitors.

**Shows:** Which specified competitors typically come after the target product (win rates).

**Parameters:**
- `product_id` (query, required): Target product ID
- `competitor_ids` (query, required): List of competitor product IDs
- `min_companies` (query): Minimum companies for significance (1-1000, default: 50)
- `limit` (query): Maximum results (1-100, default: 20)

**Example:**
```bash
# How does Salesforce perform against HubSpot, Oracle, Zoho?
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/displacement/displaced-by/specific?product_id=22&competitor_ids=32164&competitor_ids=931&competitor_ids=4988&min_companies=50" \
  -H "x-api-key: YOUR_KEY"
```

## Use Cases

### Comprehensive Competitive Analysis

Combine multiple endpoints for complete competitive intelligence:

```python
import requests

def analyze_competitor_landscape(product_id, api_key):
    """Get complete competitive landscape for a product."""
    base_url = "https://api.hip.staging.hginsights.com/copilot-playground/api/v1"
    headers = {"x-api-key": api_key}
    
    # 1. Find who this product displaces (competitors being beat)
    displacing = requests.get(
        f"{base_url}/competitors/displacement/displacing/same-category",
        params={"product_id": product_id, "limit": 10},
        headers=headers
    ).json()
    
    # 2. Find who displaces this product (threats)
    displaced_by = requests.get(
        f"{base_url}/competitors/displacement/displaced-by/same-category",
        params={"product_id": product_id, "limit": 10},
        headers=headers
    ).json()
    
    # 3. Compare install counts
    competitor_ids = [c["product_id"] for c in displacing["results"][:5]]
    installs = requests.get(
        f"{base_url}/competitors/installs",
        params={"product_id": product_id, "competitor_product_ids": competitor_ids},
        headers=headers
    ).json()
    
    return {
        "displacing": displacing["results"],
        "displaced_by": displaced_by["results"],
        "install_comparison": installs
    }
```

### Market Positioning Analysis

Compare your product against specific competitors:

```bash
# Salesforce vs top competitors
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/displacement/displacing/specific?product_id=22&competitor_ids=32164&competitor_ids=931&competitor_ids=4988&competitor_ids=211&min_companies=100" \
  -H "x-api-key: YOUR_KEY"
```

### Win/Loss Analysis

Understand competitive dynamics in both directions:

```bash
# Products you're winning against (they came before)
curl ".../displacement/displacing/same-category?product_id=22&min_companies=100"

# Products winning against you (they come after)
curl ".../displacement/displaced-by/same-category?product_id=22&min_companies=100"
```

## Understanding Results

### Displacement Rate
Percentage of companies that switched from competitor to target product.
- **0.35 (35%)** means 35% of companies using the competitor later adopted the target

### Avg Time Before (Months)
Average months between competitor installation and target installation.
- **18 months** means companies typically used the competitor for 18 months before switching

### Companies Count
Number of companies in the analysis sample.
- Use `min_companies` to filter for statistical significance
- Higher counts = more reliable patterns

## Performance Tips

**Displacement Analysis:**
- Use `min_companies` parameter to filter for statistical significance
- Start with 50-100 minimum companies for reliable patterns
- Same-category filters are fastest (indexed)

**Optimization:**
- Same-category endpoints: ~500ms-1s
- Specific competitor comparisons: ~1-2s (depends on number of competitors)
- Results are cached for frequently queried products

## Error Handling

```python
try:
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()
    
    if not data.get("success"):
        print(f"Request failed: {data}")
    
    # Check for empty results
    if data.get("total_results", 0) == 0:
        print(f"No displacement data found for product {product_id}")
        print("Try lowering min_companies threshold or checking same-category products")
        
except requests.exceptions.HTTPError as e:
    if e.response.status_code == 400:
        print("Invalid parameters - check product_id and competitor_ids")
    elif e.response.status_code == 500:
        print("Server error, retry with exponential backoff")
```

## Rate Limits

- No hard rate limits currently enforced
- Recommended: Max 10 concurrent requests per API key
- Displacement analysis may be slower with large datasets
- Use caching for frequently accessed displacement patterns

