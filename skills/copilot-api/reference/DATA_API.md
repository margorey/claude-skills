# Data APIs Reference

Complete reference for product data, taxonomy, and market segmentation APIs.

## Contents
- Products API - Install lists, product details, geographic distribution
- Product Segments API - Market segmentation by geography and company size
- Taxonomy API - Product/vendor search, attributes, categories, install counts
- Use Cases - Market segmentation, product discovery, geographic analysis
- Integration Tips - Pagination, performance optimization, similarity search

## Products API

Base path: `/api/v1/products`

### GET /products/{product_id}/installs

Get paginated list of companies that have installed a specific product.

**Parameters:**
- `product_id` (path, required): Product ID to fetch installs for
- `page` (query): Page number (starts at 1, default: 1)
- `page_size` (query): Results per page (1-100, default: 20)
- `order_by` (query): Sort field - `company_name`, `city`, `state`, `country`, `industry`, `revenue`, `employees` (default: company_name)
- `order` (query): Sort order - `asc` or `desc` (default: asc)

**Response:**
```json
{
  "success": true,
  "product_id": 22,
  "page": 1,
  "page_size": 20,
  "total_results": 20,
  "has_more": true,
  "results": [
    {
      "company_name": "Acme Corp",
      "city": "San Francisco",
      "state": "CA",
      "country": "United States",
      "industry": "Software",
      "revenue": 10000000,
      "employees": 250
    }
  ]
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/products/22/installs?page=1&page_size=50&order_by=company_name&order=asc" \
  -H "x-api-key: YOUR_KEY"
```

### GET /products/{product_id}/details

Get comprehensive product information including vendor details and install count.

**Parameters:**
- `product_id` (path, required): Product ID

**Response:**
```json
{
  "success": true,
  "data": {
    "product_id": 22,
    "product_name": "Salesforce CRM",
    "product_description": "...",
    "product_url": "https://salesforce.com",
    "vendor_name": "Salesforce",
    "vendor_url": "https://salesforce.com",
    "vendor_description": "...",
    "total_companies": 150000
  }
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/products/22/details" \
  -H "x-api-key: YOUR_KEY"
```

### GET /products/{product_id}/locations

Get geographic distribution (by state) for a product.

**Parameters:**
- `product_id` (path, required): Product ID
- `country_code` (query): 2-letter ISO code (default: "US")

**Response:**
```json
{
  "success": true,
  "product_id": 22,
  "country_code": "US",
  "total_installs": 150000,
  "results": [
    {
      "state": "CA",
      "install_count": 35000,
      "percentage": 23.3
    },
    {
      "state": "NY",
      "install_count": 28000,
      "percentage": 18.7
    }
  ]
}
```

**Example:**
```bash
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/products/22/locations?country_code=US" \
  -H "x-api-key: YOUR_KEY"
```

## Product Segments API

Base path: `/api/v1/product-segments`

### GET /product-segments

Get product segment summary data filtered by geography and employee range.

**Performance Requirements:**
- At least one indexed field filter is REQUIRED: `product_id`, `country_name`, or `employees_range`
- Maximum 100 results per request

**Parameters:**
- `product_id` (query, indexed): Filter by product ID
- `country_name` (query, indexed): Filter by country (exact match, e.g., "United States of America (the)")
- `employees_range` (query, indexed): Filter by employee range (exact match, e.g., "From 10 to 49", "From 50 to 249")
- `min_customer_count` (query): Filter by minimum customer count (not indexed, may be slower)
- `sort_by` (query): Sort field - `customer_count`, `product_name`, `vendor_name`, `country_name`, `employees_range` (default: customer_count)
- `order` (query): Sort order - `asc` or `desc` (default: desc)
- `limit` (query): Maximum results (1-100, default: 100)

**Response:**
```json
{
  "success": true,
  "total_results": 50,
  "results": [
    {
      "product_id": 211,
      "product_name": "HubSpot CRM",
      "vendor_name": "HubSpot",
      "country_name": "United States of America (the)",
      "employees_range": "From 10 to 49",
      "customer_count": 1250
    }
  ]
}
```

**Example:**
```bash
# Filter by product
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/product-segments?product_id=211&sort_by=customer_count&order=desc" \
  -H "x-api-key: YOUR_KEY"

# Filter by country and employee range
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/product-segments?country_name=United%20States%20of%20America%20(the)&employees_range=From%2010%20to%2049&min_customer_count=100" \
  -H "x-api-key: YOUR_KEY"
```

## Taxonomy API

Base path: `/api/v1/taxonomy`

### GET /taxonomy/attributes

Get all product attributes with product counts.

**Response:**
```json
{
  "success": true,
  "total_results": 45,
  "results": [
    {
      "attribute_name": "Cloud-based",
      "product_count": 1250
    },
    {
      "attribute_name": "Mobile App",
      "product_count": 890
    }
  ]
}
```

### GET /taxonomy/categories

Get all product categories with product counts.

**Response:**
```json
{
  "success": true,
  "total_results": 150,
  "results": [
    {
      "category_name": "Customer Relationship Management",
      "product_count": 325
    }
  ]
}
```

### GET /taxonomy/products

Search products using Jaro-Winkler similarity matching on product names.

**Parameters:**
- `search_term` (query, required): Product name to search (default: "HubSpot")
- `limit` (query): Maximum results (1-1000, default: 100)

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
      "attributes": ["Cloud-based", "Mobile App"],
      "categories": ["Customer Relationship Management"],
      "similarity_score": 0.95
    }
  ]
}
```

### GET /taxonomy/vendors

Search vendors using Jaro-Winkler similarity matching on vendor names.

**Parameters:**
- `search_term` (query, required): Vendor name to search (default: "HubSpot")
- `limit` (query): Maximum results (1-1000, default: 100)

**Response:**
```json
{
  "success": true,
  "total_results": 5,
  "results": [
    {
      "vendor_name": "HubSpot",
      "products": [
        {
          "product_id": 211,
          "product_name": "HubSpot CRM",
          "attributes": ["Cloud-based"],
          "categories": ["CRM"]
        }
      ],
      "similarity_score": 1.0
    }
  ]
}
```

### GET /taxonomy/product-installs

Get product install counts using similarity matching.

**Parameters:**
- `search_term` (query, required): Product name (default: "HubSpot")
- `limit` (query): Maximum results (1-1000, default: 100)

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
      "install_count": 85000,
      "similarity_score": 0.95
    }
  ]
}
```

### GET /taxonomy/vendor-installs

Get vendor install counts (aggregated across all products).

**Parameters:**
- `search_term` (query, required): Vendor name (default: "HubSpot")
- `limit` (query): Maximum results (1-1000, default: 100)

### GET /taxonomy/attribute-installs

Get install counts aggregated by product attribute.

**Response:**
```json
{
  "success": true,
  "total_results": 45,
  "results": [
    {
      "attribute_name": "Cloud-based",
      "total_installs": 5000000
    }
  ]
}
```

### GET /taxonomy/category-installs

Get install counts aggregated by product category.

**Response:**
```json
{
  "success": true,
  "total_results": 150,
  "results": [
    {
      "category_name": "Customer Relationship Management",
      "total_installs": 2500000
    }
  ]
}
```

## Use Cases

### Market Segmentation Analysis

Analyze product adoption by geography and company size:

```bash
# Get HubSpot CRM adoption in US by employee size
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/product-segments?product_id=211&country_name=United%20States%20of%20America%20(the)&sort_by=customer_count&order=desc&limit=50" \
  -H "x-api-key: YOUR_KEY"
```

### Product Discovery

Find similar products and their market penetration:

```bash
# Search for CRM products
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/taxonomy/products?search_term=CRM&limit=20" \
  -H "x-api-key: YOUR_KEY"

# Get install counts for discovered products
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/taxonomy/product-installs?search_term=CRM&limit=20" \
  -H "x-api-key: YOUR_KEY"
```

### Geographic Analysis

Analyze product distribution by location:

```bash
# Get Salesforce geographic distribution
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/products/22/locations?country_code=US" \
  -H "x-api-key: YOUR_KEY"
```

### Company-Level Analysis

Get detailed list of companies using a product:

```bash
# Get paginated company list for Salesforce
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/products/22/installs?page=1&page_size=100&order_by=revenue&order=desc" \
  -H "x-api-key: YOUR_KEY"
```

## Integration Tips

**Pagination:**
```python
def get_all_installs(product_id):
    """Get all installs using pagination."""
    page = 1
    all_results = []
    
    while True:
        response = requests.get(
            f"{base_url}/api/v1/products/{product_id}/installs",
            params={"page": page, "page_size": 100},
            headers={"x-api-key": api_key}
        )
        data = response.json()
        all_results.extend(data["results"])
        
        if not data["has_more"]:
            break
        page += 1
    
    return all_results
```

**Performance Optimization:**

For product segments API, always include at least one indexed field:
```python
# ✓ Good - uses indexed field (product_id)
params = {"product_id": 211, "min_customer_count": 100}

# ✗ Bad - only non-indexed field (slow)
params = {"min_customer_count": 100}
```

**Similarity Search:**

Taxonomy endpoints use Jaro-Winkler similarity - best for finding similar names even with typos:
```bash
# Will match "HubSpot CRM", "HubSpot Marketing", etc.
curl "https://api.hip.staging.hginsights.com/copilot-playground/api/v1/taxonomy/products?search_term=hubspot&limit=50"
```

