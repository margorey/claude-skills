# Competitive Analysis API

## Contents
- Deterministic Analysis Workflow (Perplexity + Gemini)
- Cached v3 Workflow (Fastest)
- Health Check
- Use Cases and Examples

## Overview

AI-powered competitor identification and analysis using two workflows:
1. **Deterministic**: Perplexity analysis + parallel search + Gemini ranking (~3-5s)
2. **Cached v3**: Precomputed mappings for instant results (~100-200ms)

**Base path:** `/api/v1/competitive-analysis`

## POST /competitive-analysis

Analyze competitors using deterministic workflow with AI-powered analysis.

**Workflow:**
1. Perplexity analysis for competitor identification and keyword extraction
2. Parallel database search (fuzzy, semantic, full-text) using extracted keywords
3. Gemini-powered ranking and intelligent selection

**Best for:** Reliable, structured competitive analysis with consistent results.

**Request:**
```json
{
  "company_identifier": "Salesforce",
  "k": 10
}
```

**Parameters:**
- `company_identifier` (required): Company name, product name, or domain (e.g., "Salesforce", "HubSpot CRM", "salesforce.com")
- `k` (optional): Number of competitors to return (default: 10)

**Response:**
```json
{
  "success": true,
  "company_identifier": "Salesforce",
  "competitors": [
    {
      "product_id": 32164,
      "product_name": "HubSpot CRM",
      "vendor_name": "HubSpot",
      "category": "CRM",
      "install_count": 85000,
      "relevance_score": 0.92,
      "reasoning": "Direct competitor in CRM space with similar features..."
    }
  ],
  "analysis_method": "deterministic",
  "keywords_extracted": ["crm", "sales", "automation", "customer management"],
  "processing_time_ms": 3450
}
```

**Example:**
```bash
curl -X POST "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitive-analysis" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "company_identifier": "Salesforce",
    "k": 10
  }'
```

## POST /competitive-analysis/sql

Analyze competitors using cached v3 workflow (fastest option).

**Workflow:**
1. Product name/domain mapping to find source product ID
2. Fast cached lookup to retrieve competitor IDs
3. Database enrichment for full competitor details

**Best for:** Fastest competitive analysis using precomputed cached mappings.

**Request:**
```json
{
  "company_identifier": "HubSpot CRM",
  "product_id": 211,
  "k": 10
}
```

**Parameters:**
- `company_identifier` (required): Company name, product name, or domain
- `product_id` (optional): Direct product ID if known (skips mapping step)
- `k` (optional): Number of competitors to return (default: 10)

**Response:**
```json
{
  "success": true,
  "company_identifier": "HubSpot CRM",
  "product_id": 211,
  "competitors": [
    {
      "product_id": 22,
      "product_name": "Salesforce CRM",
      "vendor_name": "Salesforce",
      "category": "CRM",
      "install_count": 150000,
      "cached_rank": 1
    }
  ],
  "analysis_method": "cached_v3",
  "cache_hit": true,
  "processing_time_ms": 120
}
```

**Example:**
```bash
curl -X POST "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitive-analysis/sql" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "company_identifier": "HubSpot CRM",
    "k": 10
  }'
```

## GET /competitive-analysis/health

Health check for competitive analysis service and dependencies.

**Response:**
```json
{
  "status": "healthy",
  "perplexity_api": "available",
  "gemini_api": "available",
  "database": "connected",
  "timestamp": "2025-11-03T12:00:00Z"
}
```

## Use Cases

### Quick Competitive Intelligence

Use AI-powered analysis for rapid insights:

```bash
# Get top 15 competitors for any company
curl -X POST "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitive-analysis/sql" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_identifier": "Datadog", "k": 15}'
```

### Domain-Based Analysis

Works with company domains:

```bash
curl -X POST "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitive-analysis" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_identifier": "salesforce.com", "k": 20}'
```

### Product-Specific Analysis

If you know the product ID, use cached endpoint for fastest results:

```bash
curl -X POST "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/competitive-analysis/sql" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_identifier": "Salesforce CRM", "product_id": 22, "k": 10}'
```

## When to Use Which Workflow

### Deterministic Workflow (`/competitive-analysis`)
**Use when:**
- Need AI-powered reasoning and analysis
- Want keyword extraction insights
- Product not in cached mappings
- Need comprehensive competitor identification
- Flexibility in input format (names, domains, descriptions)

**Characteristics:**
- Processing time: ~3-5 seconds
- Uses Perplexity + Gemini
- Includes reasoning for each competitor
- Extracts relevant keywords

### Cached v3 Workflow (`/competitive-analysis/sql`)
**Use when:**
- Need fastest possible results
- Product exists in database
- Using precomputed competitor mappings
- Building real-time UI features
- Known product IDs

**Characteristics:**
- Processing time: ~100-200ms
- Uses precomputed cache
- Optimized for speed
- Cache hit indicator in response

## Performance Comparison

| Workflow | Speed | AI-Powered | Reasoning | Best For |
|----------|-------|------------|-----------|----------|
| Deterministic | ~3-5s | Yes | Yes | Comprehensive analysis |
| Cached v3 | ~100-200ms | No | No | Fast lookups |

## Error Handling

```python
import requests

def analyze_competitors_with_fallback(identifier, api_key, k=10):
    """Try cached first, fall back to deterministic."""
    base_url = "https://api.hip.staging.hginsights.com/copilot-playground/api/v1"
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    
    # Try cached endpoint first
    try:
        response = requests.post(
            f"{base_url}/competitive-analysis/sql",
            headers=headers,
            json={"company_identifier": identifier, "k": k},
            timeout=5
        )
        
        if response.ok:
            data = response.json()
            if data.get("cache_hit"):
                print(f"Cache hit! {len(data['competitors'])} competitors found")
                return data
    except requests.exceptions.Timeout:
        print("Cached endpoint timeout, trying deterministic...")
    
    # Fall back to deterministic
    try:
        response = requests.post(
            f"{base_url}/competitive-analysis",
            headers=headers,
            json={"company_identifier": identifier, "k": k},
            timeout=10
        )
        response.raise_for_status()
        
        data = response.json()
        print(f"Deterministic analysis complete: {len(data['competitors'])} competitors")
        return data
        
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e.response.status_code} - {e.response.text}")
        raise
```

## Response Fields

### Deterministic Response
- `company_identifier`: Input identifier
- `competitors`: Array of competitor objects
  - `product_id`: Database product ID
  - `product_name`: Product name
  - `vendor_name`: Vendor/company name
  - `category`: Product category
  - `install_count`: Number of companies using product
  - `relevance_score`: AI-computed relevance (0-1)
  - `reasoning`: AI explanation for inclusion
- `analysis_method`: Always "deterministic"
- `keywords_extracted`: Keywords found by AI
- `processing_time_ms`: Analysis duration

### Cached v3 Response
- `company_identifier`: Input identifier
- `product_id`: Resolved product ID
- `competitors`: Array of competitor objects
  - `product_id`: Database product ID
  - `product_name`: Product name
  - `vendor_name`: Vendor/company name
  - `category`: Product category
  - `install_count`: Number of companies using product
  - `cached_rank`: Pre-computed ranking
- `analysis_method`: Always "cached_v3"
- `cache_hit`: Boolean indicating cache success
- `processing_time_ms`: Query duration

## Rate Limits

- No hard rate limits currently enforced
- Recommended: Max 10 concurrent requests per API key
- Cached endpoints support higher throughput
- Deterministic endpoint limited by AI API rate limits

## Best Practices

1. **Try cached first**: Start with `/competitive-analysis/sql` for speed
2. **Fall back to deterministic**: Use `/competitive-analysis` when cache misses
3. **Cache responses**: Store results client-side for repeated queries
4. **Use product IDs when known**: Speeds up cached lookups
5. **Monitor processing times**: Adjust k parameter if responses are slow
6. **Handle timeouts**: Implement retry logic with exponential backoff

