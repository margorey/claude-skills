---
name: integrating-copilot-api
description: Connect to the Copilot API for competitive intelligence and market analysis. Use when integrating with competitive intelligence agents, TrustRadius reviews, competitor search, displacement analysis, product data, taxonomy, market segmentation, or TAM/SAM/SOM analysis. Provides RESTful API with streaming support and comprehensive data APIs.
---

# Copilot API Integration

## Overview

Provides competitive intelligence and market data via:
- AI agents for conversational analysis
- Product, taxonomy, and segmentation APIs
- Competitor search and displacement analysis
- AI-powered competitive analysis

**Base URLs:**
- Staging: `https://api.hip.staging.hginsights.com/copilot-playground`
- Local: `http://localhost:8000/copilot-playground`

**Authentication:** Staging requires `x-api-key` header.

## Quick Start

### List agents
```bash
curl https://api.hip.staging.hginsights.com/copilot-playground/api/v1/agents \
  -H "x-api-key: YOUR_API_KEY"
```

Returns 6 agents: `competitive_intelligence`, `discovery_website_copilot`, `tam_specialist`, `sam_specialist`, `som_specialist`, `competitor_specialist`.

### Invoke agent (blocking)
```bash
curl -X POST ".../api/v1/agents/competitive_intelligence/threads/thread_123/invoke" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Find competitors to HubSpot CRM"}'
```

### Stream agent (SSE)
```bash
curl -N -X POST ".../api/v1/agents/competitive_intelligence/threads/thread_123/stream" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Analyze Datadog vs Splunk using TrustRadius reviews"}'
```

## Common Workflows

### Competitive Analysis
1. Get TrustRadius reviews for your product
2. Get reviews for competitor
3. Analyze intelligence (weaknesses, strengths, triggers)
4. Generate 3-email takeout campaign

**Example:**
```bash
# Step 1: Get reviews
curl -X POST ".../threads/analysis_1/invoke" \
  -d '{"message": "Get TrustRadius reviews for Datadog"}'

# Step 2: Compare
curl -X POST ".../threads/analysis_1/invoke" \
  -d '{"message": "Compare with Splunk"}'

# Step 3: Generate campaign
curl -X POST ".../threads/analysis_1/invoke" \
  -d '{"message": "Generate takeout campaign for Splunk users"}'
```

### Competitor Discovery
1. Semantic search for competitors by features/capabilities
2. Analyze displacement patterns (who came before/after)
3. Compare install counts for market share

**Example:**
```bash
# Find competitors
curl -X POST ".../threads/discovery_1/invoke" \
  -d '{"message": "Find CRM competitors using semantic search for email automation and pipeline management"}'

# Analyze displacement
curl -X POST ".../threads/discovery_1/invoke" \
  -d '{"message": "Show displacement patterns for HubSpot"}'
```

**Full workflow details:** [reference/WORKFLOWS.md](reference/WORKFLOWS.md)

## API Groups

### 1. Agents API
Conversational AI agents built on LangGraph.

**Key endpoints:**
- `GET /api/v1/agents` - List agents
- `POST /api/v1/agents/{alias}/threads/{id}/invoke` - Blocking
- `POST /api/v1/agents/{alias}/threads/{id}/stream` - Streaming (SSE)
- `GET /api/v1/agents/{alias}/threads/{id}` - Get thread state

**Features:**
- Thread-based conversation persistence
- Multi-turn conversations with context
- Streaming and blocking modes

**See:** [reference/API_REFERENCE.md](reference/API_REFERENCE.md)

### 2. Competitors API
Search and displacement analysis.

**Search methods:**
- Fuzzy search (name matching with typos)
- Semantic search (feature/capability matching)
- Full-text search (keyword across all content)

**Displacement analysis:**
- Same-category competitors (who came before/after)
- Specific competitor comparisons
- Install count comparisons

**See:** [reference/COMPETITORS_SEARCH.md](reference/COMPETITORS_SEARCH.md), [reference/COMPETITORS_DISPLACEMENT.md](reference/COMPETITORS_DISPLACEMENT.md)

### 3. Competitive Analysis API
AI-powered competitor identification and ranking.

**Workflows:**
- Deterministic: Perplexity + Gemini analysis (~3-5s)
- Cached: Precomputed mappings (~100-200ms)

**See:** [reference/COMPETITIVE_ANALYSIS.md](reference/COMPETITIVE_ANALYSIS.md)

### 4. Products API
Product details and company install data.

**Endpoints:**
- `GET /products/{id}/details` - Product info
- `GET /products/{id}/installs` - Paginated company list
- `GET /products/{id}/locations` - Geographic distribution

**See:** [reference/DATA_API.md](reference/DATA_API.md)

### 5. Product Segments API
Market segmentation by geography and company size.

**Filters:** product_id, country_name, employees_range (at least one required)

**See:** [reference/DATA_API.md](reference/DATA_API.md)

### 6. Taxonomy API
Product taxonomy, attributes, categories, install counts.

**Search:** Products/vendors by similarity (Jaro-Winkler)

**See:** [reference/DATA_API.md](reference/DATA_API.md)

## Available Agents

### Competitive Intelligence Expert
**Alias:** `competitive_intelligence`

**Capabilities:**
- TrustRadius reviews (Datadog, Elasticsearch, Splunk, New Relic, Sumo Logic)
- Competitive intelligence extraction
- 3-email campaign generation
- Competitor discovery (fuzzy, semantic, full-text)
- Displacement analysis

**Example:**
```json
{"message": "Get TrustRadius reviews for Datadog and Splunk, then generate a takeout campaign"}
```

### Discovery Website Copilot
**Alias:** `discovery_website_copilot`

Supervisor for UI orchestration and multi-agent coordination.

**Context required:**
```json
{
  "message": "Compare Splunk and Elasticsearch",
  "context": {
    "page": "competitive",
    "selections": {
      "product_id": "datadog_npm",
      "product_name": "Datadog NPM"
    }
  }
}
```

### Market Analysis Specialists
- **TAM Specialist** (`tam_specialist`) - Total Addressable Market
- **SAM Specialist** (`sam_specialist`) - Serviceable Addressable Market
- **SOM Specialist** (`som_specialist`) - Serviceable Obtainable Market
- **Competitor Specialist** (`competitor_specialist`) - Deep research

## Thread Management

Threads persist conversation state. Use same `thread_id` for multi-turn conversations.

**Multi-turn example:**
```bash
# Turn 1
curl -X POST ".../threads/session_abc/invoke" \
  -d '{"message": "Get TrustRadius reviews for Datadog"}'

# Turn 2 (remembers context)
curl -X POST ".../threads/session_abc/invoke" \
  -d '{"message": "Compare with Splunk"}'

# Turn 3 (uses previous analysis)
curl -X POST ".../threads/session_abc/invoke" \
  -d '{"message": "Generate campaign"}'
```

**Thread naming:**
- User sessions: `user_{id}_session_{timestamp}`
- Analysis: `analysis_{company}_vs_{competitor}`
- Campaigns: `campaign_{target}_{date}`

## Integration Patterns

### Streaming vs Blocking

**Use streaming (`/stream`):**
- Real-time chat interfaces
- Progressive results display
- Long-running analyses
- Better UX with immediate feedback

**Use blocking (`/invoke`):**
- Batch processing
- Backend integrations
- Simpler error handling
- Need complete response

### Error Handling

**Streaming:**
```javascript
for await (const event of streamAgent(...)) {
  if (event.metadata.error) {
    handleError(event.metadata.error);
  }
}
```

**Blocking:**
```javascript
try {
  const response = await fetch(url, {method: 'POST', body: JSON.stringify(request)});
  if (!response.ok) throw new Error(await response.text());
  return await response.json();
} catch (error) {
  console.error('Request failed:', error);
}
```

## Response Structures

**AI Message:**
```json
{
  "content": "Response text",
  "type": "ai",
  "id": "run_...",
  "additional_kwargs": {"usage": {"input_tokens": 1234}},
  "response_metadata": {"model": "claude-3-7-sonnet-20250219"}
}
```

**Tool Message (structured data):**
```json
{
  "content": "{\"type\": \"IntelligenceSummaryCard\", \"data\": {...}}",
  "type": "tool",
  "name": "analyze_competitive_intelligence"
}
```

**UI Component Types:**
- `IntelligenceSummaryCard` - Competitive intelligence summary
- `EmailCard` - Campaign email with subject, body, timing
- `CompetitorCard` - Product details
- `DisplacementCard` - Market displacement data

## SDK Integration

Complete SDK implementations with error handling and streaming:

**Python:** [reference/PYTHON_SDK.md](reference/PYTHON_SDK.md)
```python
client = CopilotAPIClient(api_key, base_url)
result = client.invoke_agent("competitive_intelligence", "session_1", "Find competitors to HubSpot")
```

**TypeScript:** [reference/TYPESCRIPT_SDK.md](reference/TYPESCRIPT_SDK.md)
```typescript
const client = new CopilotAPIClient(apiKey, baseUrl);
const result = await client.invokeAgent('competitive_intelligence', 'session_1', 'Find competitors to HubSpot');
```

## Troubleshooting

**404 - Agent Not Found:** Use `/api/v1/agents` to list valid aliases

**401 - Unauthorized:** Verify `x-api-key` header included

**500 - Internal Server Error:** Check request body has `message` field

**Streaming drops:** Add `Cache-Control: no-cache` header, implement reconnection with exponential backoff

**Empty responses:** Verify correct agent for task. TrustRadius product IDs: `datadog`, `elasticsearch`, `splunk`, `new-relic`, `sumo-logic`

## Performance

**Response times:**
- Simple queries: 2-5s
- TrustRadius reviews: 5-10s
- Campaign generation: 15-30s

**Limits:**
- No hard rate limits
- Recommended: Max 10 concurrent streams per API key

**Optimization:**
- Reuse thread IDs for related queries
- Use streaming for long operations
- Cache agent list (rarely changes)

## Reference Documentation

**API Documentation:**
- [reference/API_REFERENCE.md](reference/API_REFERENCE.md) - Complete agents API with schemas
- [reference/COMPETITORS_SEARCH.md](reference/COMPETITORS_SEARCH.md) - Competitor search methods
- [reference/COMPETITORS_DISPLACEMENT.md](reference/COMPETITORS_DISPLACEMENT.md) - Displacement analysis
- [reference/COMPETITIVE_ANALYSIS.md](reference/COMPETITIVE_ANALYSIS.md) - AI-powered analysis
- [reference/DATA_API.md](reference/DATA_API.md) - Products, segments, taxonomy

**SDK Examples:**
- [reference/PYTHON_SDK.md](reference/PYTHON_SDK.md) - Python client with async support
- [reference/TYPESCRIPT_SDK.md](reference/TYPESCRIPT_SDK.md) - TypeScript/JavaScript client
- [reference/TYPESCRIPT_REACT.md](reference/TYPESCRIPT_REACT.md) - React hooks and components

**Integration Patterns:**
- [reference/WORKFLOWS.md](reference/WORKFLOWS.md) - 10+ common patterns and best practices

**Additional Resources:**
- Interactive API Docs: `https://api.hip.staging.hginsights.com/copilot-playground/docs/v1`
- OpenAPI Schema: `https://api.hip.staging.hginsights.com/copilot-playground/openapi/v1.json`

