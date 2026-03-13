# Competitor Search APIs

## Contents
- Fuzzy Search (name matching with typos)
- Semantic Search (feature/capability matching)
- Full-Text Search (keyword search)
- Install Counts Comparison
- Use Cases and Examples

## Overview

Three search methods for discovering competitors based on different criteria.

**Base path:** `/api/v1/competitors`

## GET /competitors/fuzzy

Search for competitors using fuzzy/trigram similarity matching on company and product names.

**Best for:** Finding products when you have specific names, even with misspellings.

**Parameters:**
- `keywords` (query, required): List of company or product names (can specify multiple times)
- `limit` (query): Maximum results per keyword (1-50, default: 5)

**Response:**
```json
{
  "success": true,
  "total_results": 15,
  "results": [
    {
      "product_id": 22,
      "product_name": "Salesforce CRM",
      "vendor_name": "Salesforce",
      "category": "Customer Relationship Management",
      "install_count": 150000,
      "similarity_score": 0.92
    }
  ]
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/fuzzy?keywords=Salesforce&keywords=Oracle&limit=5" \
  -H "x-api-key: YOUR_KEY"
```

**Uses PostgreSQL trigram similarity with threshold of 0.7. Results ranked by install count.**

## GET /competitors/semantic

Search for competitors using semantic vector similarity on product descriptions.

**Best for:** Finding products based on features, capabilities, or use cases rather than exact names.

**Parameters:**
- `query` (query, required): Detailed description of features/capabilities/use cases
- `limit` (query): Maximum results (1-50, default: 10)

**Response:**
```json
{
  "success": true,
  "total_results": 10,
  "results": [
    {
      "product_id": 211,
      "product_name": "HubSpot CRM",
      "vendor_name": "HubSpot",
      "description": "Customer relationship management with email tracking...",
      "category": "CRM",
      "install_count": 85000,
      "relevance_score": 0.88
    }
  ]
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/semantic?query=customer%20relationship%20management%20software%20with%20email%20tracking&limit=10" \
  -H "x-api-key: YOUR_KEY"
```

**Uses vector embeddings for semantic matching. Results ranked by relevance then install count.**

## GET /competitors/fulltext

Search for competitors using full-text search across all product content.

**Best for:** Finding products where keywords appear anywhere in product data.

**Parameters:**
- `keywords` (query, required): List of keywords for full-text search
- `limit` (query): Maximum results per keyword (1-50, default: 5)

**Response:**
```json
{
  "success": true,
  "total_results": 12,
  "results": [
    {
      "product_id": 32164,
      "product_name": "HubSpot Marketing Hub",
      "vendor_name": "HubSpot",
      "category": "Marketing Automation",
      "install_count": 65000,
      "text_rank": 0.85
    }
  ]
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/fulltext?keywords=customer&keywords=relationship&limit=5" \
  -H "x-api-key: YOUR_KEY"
```

**Uses PostgreSQL full-text search (ts_rank). Results ranked by relevance then install count.**

## GET /competitors/installs

Compare install counts between a product and its competitors.

**Shows:** Market penetration and popularity metrics.

**Parameters:**
- `product_id` (query, required): Target product ID (e.g., 22 for Salesforce CRM)
- `competitor_product_ids` (query, required): List of competitor product IDs to compare

**Response:**
```json
{
  "success": true,
  "total_results": 4,
  "products": [
    {
      "product_id": 22,
      "product_name": "Salesforce CRM",
      "vendor_name": "Salesforce",
      "company_count": 150000
    }
  ],
  "competitors": [
    {
      "product_id": 32164,
      "product_name": "HubSpot CRM",
      "vendor_name": "HubSpot",
      "company_count": 85000
    },
    {
      "product_id": 931,
      "product_name": "Oracle CRM",
      "vendor_name": "Oracle",
      "company_count": 95000
    }
  ]
}
```

**Results sorted by company count (descending).**

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/installs?product_id=22&competitor_product_ids=32164&competitor_product_ids=931&competitor_product_ids=4988" \
  -H "x-api-key: YOUR_KEY"
```

## Search Strategy Guide

### When to Use Each Search Method

**Fuzzy Search** (`/fuzzy`):
- ✓ You know company/product names
- ✓ Names might be misspelled
- ✓ Want exact name matches
- Example: "salesforce", "hubspot", "oracle crm"

**Semantic Search** (`/semantic`):
- ✓ Searching by features/capabilities
- ✓ Don't know specific product names
- ✓ Looking for similar solutions
- Example: "customer relationship management with email tracking and automation"

**Full-Text Search** (`/fulltext`):
- ✓ Keywords appear anywhere in product data
- ✓ Broader search across descriptions
- ✓ Multiple keyword combinations
- Example: ["customer", "relationship", "management"]

## Use Cases

### Discovery: Find Competitors by Description

Use semantic search to find competitors based on capabilities:

```bash
# Find CRM products with specific features
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/semantic?query=cloud-based%20CRM%20with%20email%20marketing%20automation%20and%20sales%20pipeline%20management&limit=20" \
  -H "x-api-key: YOUR_KEY"
```

### Fuzzy Name Matching

Find products even with typos or partial names:

```bash
# Will match "Salesforce", "Sales Force", etc.
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/fuzzy?keywords=salesforc&keywords=hubspt&limit=10" \
  -H "x-api-key: YOUR_KEY"
```

### Install Count Comparison

Compare market penetration across competitors:

```bash
# Compare top CRM products
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitors/installs?product_id=22&competitor_product_ids=32164&competitor_product_ids=931&competitor_product_ids=4988&competitor_product_ids=211" \
  -H "x-api-key: YOUR_KEY"
```

## Performance Tips

**Search Optimization:**
- Fuzzy search: Use partial names for broader results
- Semantic search: Use detailed descriptions for better matches
- Full-text search: Combine related keywords

**Rate Limits:**
- No hard rate limits currently enforced
- Recommended: Max 10 concurrent requests per API key

## Error Handling

```python
try:
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()
    
    if not data.get("success"):
        print(f"Request failed: {data}")
        
except requests.exceptions.HTTPError as e:
    if e.response.status_code == 400:
        print("Invalid parameters")
    elif e.response.status_code == 500:
        print("Server error, retry with exponential backoff")
```

