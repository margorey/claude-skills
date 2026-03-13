# Common Integration Workflows

## Workflow 1: Competitive Intelligence Analysis

**Goal:** Analyze competitors using TrustRadius reviews and generate campaigns

**Steps:**

1. Get reviews for your product
2. Get reviews for competitor  
3. Analyze competitive intelligence
4. Generate takeout campaign

**Implementation:**

```bash
# Step 1: Get your product reviews
curl -X POST ".../agents/competitive_intelligence/threads/analysis_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Get TrustRadius reviews for Elasticsearch"}'

# Step 2: Get competitor reviews  
curl -X POST ".../agents/competitive_intelligence/threads/analysis_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Get TrustRadius reviews for Datadog"}'

# Step 3: Analyze intelligence
curl -X POST ".../agents/competitive_intelligence/threads/analysis_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Analyze competitive intelligence comparing Elasticsearch (customer) vs Datadog (competitor) for DevOps teams"}'

# Step 4: Generate campaign
curl -X POST ".../agents/competitive_intelligence/threads/analysis_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Generate a 3-email takeout campaign targeting Datadog users"}'
```

**Expected Results:**
- Step 1: TrustRadius reviews for Elasticsearch
- Step 2: TrustRadius reviews for Datadog
- Step 3: `IntelligenceSummaryCard` with weaknesses, strengths, triggers
- Step 4: Three `EmailCard` objects (Day 1, Day 3, Day 7 emails)

## Workflow 2: Competitor Discovery

**Goal:** Find and analyze competitors in your market

**Steps:**

1. Semantic search for competitors
2. Displacement analysis  
3. Install comparison
4. Deep-dive on top competitors

**Implementation:**

```bash
# Step 1: Semantic search
curl -X POST ".../agents/competitive_intelligence/threads/discovery_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Find competitors in the CRM and marketing automation space using semantic search"}'

# Step 2: Displacement analysis
curl -X POST ".../agents/competitive_intelligence/threads/discovery_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Show me what products are displacing HubSpot in the market"}'

# Step 3: Install comparison
curl -X POST ".../agents/competitive_intelligence/threads/discovery_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Compare install counts between HubSpot, Salesforce, and Marketo"}'

# Step 4: Deep-dive
curl -X POST ".../agents/competitor_specialist/threads/discovery_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Analyze Salesforce in detail"}'
```

**Expected Results:**
- Step 1: List of competitor products with descriptions
- Step 2: `DisplacementCard` objects showing market trends
- Step 3: Install count comparisons
- Step 4: Detailed competitor analysis

## Workflow 3: UI-Driven Interaction

**Goal:** Use supervisor agent with full UI context for personalized analysis

**Implementation:**

```bash
curl -X POST ".../agents/discovery_website_copilot/threads/ui_session_1/stream" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Generate a competitive campaign for Splunk users",
    "context": {
      "page": "competitive",
      "view": "campaigns",
      "selections": {
        "product_id": "datadog_apm",
        "product_name": "Datadog APM",
        "vendor_name": "Datadog",
        "category_name": "Application Performance Management"
      }
    }
  }'
```

**Supervisor Actions:**
1. Delegates to Competitive Intelligence Expert
2. Includes context about user's product (Datadog APM)
3. Expert generates campaign positioning Datadog vs Splunk
4. Supervisor returns consolidated result

**Expected Results:**
- Intelligence summary with Splunk weaknesses
- 3-email campaign tailored to Datadog APM positioning

## Workflow 4: Multi-Agent Coordination

**Goal:** Coordinate multiple agents for complex analysis

**Pattern:** Supervisor → Specialist 1 → Specialist 2 → Consolidate

**Implementation:**

```bash
# Single request, supervisor handles orchestration
curl -X POST ".../agents/discovery_website_copilot/threads/coord_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Compare Splunk and Elasticsearch from Datadog perspective, then generate campaign",
    "context": {
      "selections": {
        "product_id": "datadog_apm",
        "product_name": "Datadog APM"
      }
    }
  }'
```

**Supervisor Orchestration:**
1. Delegate to CI Expert: "Get TrustRadius reviews for Splunk and Elasticsearch"
2. Delegate to CI Expert: "Analyze from Datadog perspective"
3. Delegate to CI Expert: "Generate takeout campaign"
4. Return consolidated results to user

## Workflow 5: Streaming Chat Interface

**Goal:** Build real-time chat with progressive response display

**Implementation:**

```javascript
async function streamChat(message, threadId) {
  const response = await fetch(
    `${baseUrl}/api/v1/agents/competitive_intelligence/threads/${threadId}/stream`,
    {
      method: 'POST',
      headers: {
        'x-api-key': apiKey,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ message })
    }
  );

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  let fullResponse = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value);
    const lines = buffer.split('\n');
    buffer = lines.pop() || '';

    for (const line of lines) {
      if (line.startsWith('data: ')) {
        const event = JSON.parse(line.slice(6));
        
        // Check for errors
        if (event.metadata.error) {
          console.error('Error:', event.metadata.error);
          return;
        }

        // Display content progressively
        const content = event.event.content || '';
        fullResponse += content;
        updateUI(content); // Update UI with new token
      }
    }
  }

  return fullResponse;
}
```

## Workflow 6: Batch Processing

**Goal:** Process multiple queries efficiently

**Pattern:** Parallel invocations with different threads

**Implementation:**

```python
import asyncio
from copilot_client import AsyncCopilotAPIClient

async def batch_analyze(competitors, client):
    tasks = []
    
    for i, competitor in enumerate(competitors):
        task = client.invoke_agent(
            agent_alias="competitive_intelligence",
            thread_id=f"batch_{i}",
            message=f"Analyze {competitor}"
        )
        tasks.append(task)
    
    results = await asyncio.gather(*tasks)
    return results

# Usage
competitors = ["Salesforce", "HubSpot", "Marketo", "Pardot"]
results = asyncio.run(batch_analyze(competitors, client))
```

## Workflow 7: Market Sizing Analysis

**Goal:** Use TAM/SAM/SOM specialists for market analysis

**Implementation:**

```bash
# TAM Analysis
curl -X POST ".../agents/tam_specialist/threads/market_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Calculate TAM for CRM software in North America"}'

# SAM Analysis
curl -X POST ".../agents/sam_specialist/threads/market_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Calculate SAM for mid-market CRM in tech vertical"}'

# SOM Analysis  
curl -X POST ".../agents/som_specialist/threads/market_1/invoke" \
  -H "x-api-key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Calculate SOM for our CRM given current resources"}'
```

## Workflow 8: Error Recovery

**Goal:** Handle failures gracefully with retry logic

**Implementation:**

```python
import time

def invoke_with_retry(client, agent_alias, thread_id, message, max_retries=3):
    """Invoke with exponential backoff retry."""
    retry_delay = 1
    
    for attempt in range(max_retries):
        try:
            result = client.invoke_agent(
                agent_alias=agent_alias,
                thread_id=thread_id,
                message=message
            )
            return result
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 500:
                if attempt < max_retries - 1:
                    print(f"Retry {attempt + 1}/{max_retries} in {retry_delay}s...")
                    time.sleep(retry_delay)
                    retry_delay *= 2  # Exponential backoff
                else:
                    raise
            else:
                raise  # Don't retry 4xx errors

# Usage
result = invoke_with_retry(
    client,
    "competitive_intelligence",
    "session_1",
    "Find competitors to HubSpot"
)
```

## Workflow 9: Context Persistence

**Goal:** Maintain conversation state across sessions

**Pattern:** Retrieve thread state → Continue conversation

**Implementation:**

```python
# Resume existing conversation
def resume_conversation(client, agent_alias, thread_id):
    # Get previous state
    thread_state = client.get_thread(agent_alias, thread_id)
    
    print(f"Resuming conversation with {thread_state['message_count']} messages")
    
    # Continue conversation
    result = client.invoke_agent(
        agent_alias=agent_alias,
        thread_id=thread_id,
        message="Continue with the next step"
    )
    
    return result

# Usage
result = resume_conversation(
    client,
    "competitive_intelligence",
    "analysis_session_1"
)
```

## Workflow 10: Response Parsing

**Goal:** Extract structured data from tool messages

**Implementation:**

```python
import json

def extract_structured_data(response):
    """Extract UI components from tool messages."""
    structured_data = {
        'intelligence_summaries': [],
        'email_campaigns': [],
        'competitor_cards': []
    }
    
    for message in response['messages']:
        if message['type'] == 'tool':
            try:
                content = json.loads(message['content'])
                
                if content['type'] == 'IntelligenceSummaryCard':
                    structured_data['intelligence_summaries'].append(content['data'])
                elif content['type'] == 'EmailCard':
                    structured_data['email_campaigns'].append(content['data'])
                elif content['type'] == 'CompetitorCard':
                    structured_data['competitor_cards'].append(content['data'])
                    
            except (json.JSONDecodeError, KeyError):
                continue
    
    return structured_data

# Usage
result = client.invoke_agent(
    "competitive_intelligence",
    "session_1",
    "Generate campaign for Splunk users"
)

structured = extract_structured_data(result)
print(f"Found {len(structured['email_campaigns'])} emails")
```

## Best Practices Summary

**Thread Management:**
- Use descriptive thread IDs
- Reuse threads for related queries
- Check thread state before resuming

**Error Handling:**
- Implement retry logic for 500 errors
- Don't retry 4xx errors
- Log full requests for debugging

**Performance:**
- Use streaming for long operations
- Batch unrelated queries in parallel
- Cache agent list responses

**Context:**
- Always include UI context for `discovery_website_copilot`
- Keep product selections current
- Use meaningful context keys

