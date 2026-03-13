# Copilot API - Complete Reference

## Contents
- Endpoints (GET/POST for agents, threads, health checks)
- Agent-Specific Details (Competitive Intelligence Expert, Discovery Website Copilot, Market Specialists)
- Response Schemas (Message objects, Tool messages, UI components, Error responses)
- Rate Limits and Best Practices
- Thread ID Strategy and Context Management
- Streaming Best Practices
- OpenAPI Schema

## Endpoints

### GET /api/v1/agents

List all available agents with metadata.

**Headers:**
- `x-api-key`: Your API key (staging only)

**Response:**
```json
{
  "agents": [
    {
      "alias": "competitive_intelligence",
      "name": "Competitive Intelligence Expert",
      "description": "Deep competitive analysis...",
      "type": "specialist"
    }
  ],
  "count": 6
}
```

### GET /api/v1/agents/{agent_alias}/threads/{thread_id}

Retrieve complete thread state including all messages.

**Parameters:**
- `agent_alias`: One of `competitive_intelligence`, `discovery_website_copilot`, `tam_specialist`, `sam_specialist`, `som_specialist`, `competitor_specialist`
- `thread_id`: Thread identifier string

**Response:**
```json
{
  "thread_id": "session_abc",
  "agent_alias": "competitive_intelligence",
  "state": {
    "messages": [...]
  },
  "message_count": 5
}
```

**Status Codes:**
- `200`: Success
- `404`: Thread not found or invalid agent alias
- `401`: Missing or invalid API key

### POST /api/v1/agents/{agent_alias}/threads/{thread_id}/invoke

Execute agent synchronously and return complete result.

**Request Body:**
```json
{
  "message": "Your query or instruction",
  "context": {
    "page": "competitive",
    "view": "overview",
    "selections": {
      "product_id": "datadog_npm",
      "product_name": "Datadog NPM",
      "vendor_name": "Datadog",
      "category_name": "APM"
    }
  }
}
```

**Fields:**
- `message` (required): User query or instruction
- `context` (optional): UI context for `discovery_website_copilot`
  - `page`: Current page name
  - `view`: Current view name
  - `selections`: Selected product info

**Response:**
```json
{
  "messages": [
    {
      "content": "User message text",
      "type": "human",
      "id": "msg_abc123",
      "name": null,
      "additional_kwargs": {}
    },
    {
      "content": "AI response text",
      "type": "ai",
      "id": "run_xyz789",
      "name": null,
      "additional_kwargs": {
        "tool_calls": [],
        "usage": {
          "input_tokens": 1234,
          "output_tokens": 567,
          "cache_creation_input_tokens": 0,
          "cache_read_input_tokens": 0
        }
      },
      "response_metadata": {
        "model": "claude-3-7-sonnet-20250219",
        "stop_reason": "end_turn",
        "stop_sequence": null
      }
    }
  ]
}
```

**Status Codes:**
- `200`: Success
- `400`: Invalid request body
- `404`: Invalid agent alias
- `500`: Agent execution error

### POST /api/v1/agents/{agent_alias}/threads/{thread_id}/stream

Stream agent responses using Server-Sent Events (SSE).

**Request Body:** Same as `/invoke` endpoint

**Response Format:**

Each event is a JSON object with `event` and `metadata`:

```
data: {"event": {"content": "Hello", "type": "ai", "id": "run_123"}, "metadata": {"langgraph_node": "agent", "langgraph_step": 1}}

data: {"event": {"content": " world", "type": "ai", "id": "run_123"}, "metadata": {"langgraph_node": "agent", "langgraph_step": 1}}
```

**Event Fields:**
- `event.content`: Token or text chunk
- `event.type`: Message type (`ai`, `human`, `tool`)
- `event.id`: Run or message ID
- `event.additional_kwargs`: Tool calls, usage stats
- `event.response_metadata`: Model info, stop reason
- `metadata.langgraph_node`: Current graph node
- `metadata.langgraph_step`: Execution step number
- `metadata.error`: Error message if failed

**Headers:**
- `Content-Type: text/event-stream`
- `Cache-Control: no-cache`
- `Connection: keep-alive`
- `X-Accel-Buffering: no` (disables nginx buffering)

**Status Codes:**
- `200`: Streaming started successfully
- `400`: Invalid request
- `404`: Invalid agent alias
- `500`: Streaming error (check event metadata)

### GET /api/v1/agents/{agent_alias}/health

Check agent configuration and readiness.

**Response:**
```json
{
  "status": "healthy",
  "agent_alias": "competitive_intelligence",
  "agent_type": "specialist",
  "checkpointer": "postgres",
  "database_configured": true
}
```

## Agent-Specific Details

### Competitive Intelligence Expert

**Agent Alias:** `competitive_intelligence`

**Tools Available:**
- `get_trustradius_reviews(product_id)` - Fetch customer reviews
- `analyze_competitive_intelligence(customer_product, competitor_product, target_audience)` - Extract intelligence
- `generate_takeout_campaign(customer_product, competitor_product, target_audience)` - Create 3-email campaign
- Competitor search tools (fuzzy, semantic, fulltext)
- Displacement analysis tools

**TrustRadius Product IDs:**
- `datadog`
- `elasticsearch`
- `splunk`
- `new-relic`
- `sumo-logic`

**Example Queries:**
- "Get TrustRadius reviews for Datadog"
- "Analyze Splunk vs Elasticsearch weaknesses"
- "Generate takeout campaign for Splunk users"
- "Find competitors to HubSpot using semantic search"
- "What products displaced Marketo?"

### Discovery Website Copilot

**Agent Alias:** `discovery_website_copilot`

**Context Required:**
Always include UI context for personalized responses:

```json
{
  "context": {
    "page": "competitive",
    "view": "campaigns",
    "selections": {
      "product_id": "required",
      "product_name": "required",
      "vendor_name": "optional",
      "category_name": "optional"
    }
  }
}
```

**Tools Available:**
- `ask-competitive-intelligence-expert(query)` - Delegate to CI Expert
- `navigate-to-page(page, params)` - Navigate UI
- `switch-view(view, params)` - Change view
- `show-prompt-suggestions(suggestions, reason)` - Display suggestions

**Example Queries:**
- "Compare Splunk and Elasticsearch from our perspective"
- "Generate campaign for Splunk users"
- "Show me competitive landscape"
- "Navigate to campaigns page"

### Market Analysis Specialists

**TAM Specialist:** `tam_specialist`  
**SAM Specialist:** `sam_specialist`  
**SOM Specialist:** `som_specialist`  
**Competitor Specialist:** `competitor_specialist`

These agents have access to market data tools:
- Product search and taxonomy
- Vendor lookup
- Install counts
- Market segments

## Response Schemas

### Message Object

```typescript
{
  content: string;
  type: "human" | "ai" | "tool" | "system";
  id: string;
  name?: string;
  additional_kwargs?: {
    tool_calls?: ToolCall[];
    usage?: UsageStats;
  };
  response_metadata?: {
    model?: string;
    stop_reason?: string;
    stop_sequence?: string | null;
  };
}
```

### Tool Message (Structured Data)

Tool messages contain JSON-stringified data for UI components:

```json
{
  "content": "{\"type\": \"IntelligenceSummaryCard\", \"data\": {...}}",
  "type": "tool",
  "tool_call_id": "call_abc123",
  "name": "analyze_competitive_intelligence"
}
```

**UI Component Types:**
- `IntelligenceSummaryCard` - Competitive intelligence summary
- `EmailCard` - Email campaign with subject, body, timing
- `CompetitorCard` - Competitor product details
- `DisplacementCard` - Market displacement data

### Error Response

```json
{
  "detail": "Error message description"
}
```

## Rate Limits

**Current Limits:**
- No hard rate limits enforced
- Recommended maximum: 10 concurrent streaming connections per API key
- Typical response times vary by agent and query complexity

**If you exceed recommended limits:**
- Streaming connections may be throttled
- Consider implementing queue on client side

## Best Practices

### Thread ID Strategy

Use descriptive, consistent thread IDs:
- ✓ `user_123_session_1730678400`
- ✓ `analysis_hubspot_vs_salesforce`
- ✓ `campaign_splunk_2025-11-03`
- ✗ `thread1`, `test`, `abc123`

### Context Management

**For discovery_website_copilot:**
- Always include full context object
- Keep product_id and product_name current
- Update selections when user changes products

**For competitive_intelligence:**
- Context optional but helpful
- Agent maintains its own conversation state
- Thread persistence works across sessions

### Streaming Best Practices

1. Set proper headers (`Cache-Control: no-cache`)
2. Implement reconnection logic with exponential backoff
3. Handle partial messages gracefully
4. Parse each event independently
5. Monitor `metadata.error` field

### Error Handling Strategy

1. Catch network errors at transport layer
2. Check HTTP status codes before parsing
3. Parse error messages from `detail` field
4. Implement retry logic for 500 errors
5. Log full request/response for debugging

## OpenAPI Schema

Complete OpenAPI specification available at:
`https://api.hip.staging.hginsights.com/copilot-playground/openapi/v1.json`

Interactive API docs:
`https://api.hip.staging.hginsights.com/copilot-playground/docs/v1`

