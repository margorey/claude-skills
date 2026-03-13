# TypeScript/JavaScript SDK Integration

## Contents
- Installation and Setup
- Complete Client Implementation (TypeScript class)
- Usage Examples (list agents, invoke, streaming, multi-turn, context, error handling)
- Streaming with Reconnection Logic
- Browser EventSource Alternative
- Testing with Jest/Vitest
- React Integration (see TYPESCRIPT_REACT.md)

## Installation

```bash
npm install node-fetch  # For Node.js
# Or use built-in fetch in modern browsers/Node 18+
```

## Complete Client Implementation

```typescript
interface AgentContext {
  page?: string;
  view?: string;
  selections?: {
    product_id?: string;
    product_name?: string;
    vendor_name?: string;
    category_name?: string;
  };
}

interface AgentRequest {
  message: string;
  context?: AgentContext;
}

interface Message {
  content: string;
  type: 'human' | 'ai' | 'tool' | 'system';
  id: string;
  name?: string;
  additional_kwargs?: Record<string, any>;
  response_metadata?: Record<string, any>;
}

interface AgentResponse {
  messages: Message[];
}

interface StreamEvent {
  event: Partial<Message>;
  metadata: {
    langgraph_node?: string;
    langgraph_step?: number;
    error?: string;
  };
}

class CopilotAPIClient {
  private apiKey: string;
  private baseUrl: string;

  constructor(apiKey: string, baseUrl: string) {
    this.apiKey = apiKey;
    this.baseUrl = baseUrl.replace(/\/$/, '');
  }

  private get headers() {
    return {
      'x-api-key': this.apiKey,
      'Content-Type': 'application/json',
    };
  }

  async listAgents(): Promise<any> {
    const response = await fetch(`${this.baseUrl}/api/v1/agents`, {
      headers: { 'x-api-key': this.apiKey },
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${await response.text()}`);
    }

    return response.json();
  }

  async getThread(agentAlias: string, threadId: string): Promise<any> {
    const response = await fetch(
      `${this.baseUrl}/api/v1/agents/${agentAlias}/threads/${threadId}`,
      { headers: { 'x-api-key': this.apiKey } }
    );

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${await response.text()}`);
    }

    return response.json();
  }

  async invokeAgent(
    agentAlias: string,
    threadId: string,
    message: string,
    context?: AgentContext
  ): Promise<AgentResponse> {
    const url = `${this.baseUrl}/api/v1/agents/${agentAlias}/threads/${threadId}/invoke`;
    
    const payload: AgentRequest = { message };
    if (context) {
      payload.context = context;
    }

    const response = await fetch(url, {
      method: 'POST',
      headers: this.headers,
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${await response.text()}`);
    }

    return response.json();
  }

  async *streamAgent(
    agentAlias: string,
    threadId: string,
    message: string,
    context?: AgentContext
  ): AsyncGenerator<StreamEvent, void, unknown> {
    const url = `${this.baseUrl}/api/v1/agents/${agentAlias}/threads/${threadId}/stream`;
    
    const payload: AgentRequest = { message };
    if (context) {
      payload.context = context;
    }

    const response = await fetch(url, {
      method: 'POST',
      headers: this.headers,
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${await response.text()}`);
    }

    if (!response.body) {
      throw new Error('Response body is null');
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = '';

    while (true) {
      const { done, value } = await reader.read();
      
      if (done) break;

      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split('\n');
      buffer = lines.pop() || '';

      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = JSON.parse(line.slice(6));
          yield data;
        }
      }
    }
  }

  async healthCheck(agentAlias: string): Promise<any> {
    const response = await fetch(
      `${this.baseUrl}/api/v1/agents/${agentAlias}/health`,
      { headers: { 'x-api-key': this.apiKey } }
    );

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${await response.text()}`);
    }

    return response.json();
  }
}

// Export for module systems
export { CopilotAPIClient };
export type { AgentContext, AgentRequest, AgentResponse, StreamEvent, Message };
```

## Usage Examples

### List Agents

```typescript
async function exampleListAgents() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  const agents = await client.listAgents();
  console.log(`Available agents: ${agents.count}`);
  for (const agent of agents.agents) {
    console.log(`  - ${agent.alias}: ${agent.description}`);
  }
}
```

### Invoke Agent (Blocking)

```typescript
async function exampleInvokeBlocking() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  const result = await client.invokeAgent(
    'competitive_intelligence',
    'analysis_session_1',
    'Find competitors to HubSpot CRM'
  );

  // Extract AI response
  for (const msg of result.messages) {
    if (msg.type === 'ai') {
      console.log(`AI: ${msg.content}`);
    }
  }
}
```

### Stream Agent (SSE)

```typescript
async function exampleStreaming() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  process.stdout.write('Streaming response: ');

  for await (const event of client.streamAgent(
    'competitive_intelligence',
    'stream_session_1',
    'Analyze Datadog vs Splunk using TrustRadius reviews'
  )) {
    // Check for errors
    if (event.metadata.error) {
      console.error(`\nError: ${event.metadata.error}`);
      break;
    }

    // Print content as it arrives
    const content = event.event.content || '';
    if (content) {
      process.stdout.write(content);
    }
  }

  console.log();
}
```

### Multi-Turn Conversation

```typescript
async function exampleMultiTurn() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  const threadId = 'conversation_123';

  // Turn 1
  await client.invokeAgent(
    'competitive_intelligence',
    threadId,
    'Get TrustRadius reviews for Datadog'
  );
  console.log('Turn 1 complete');

  // Turn 2 (agent remembers context)
  await client.invokeAgent(
    'competitive_intelligence',
    threadId,
    'Now compare it with Splunk'
  );
  console.log('Turn 2 complete');

  // Turn 3 (uses previous analysis)
  await client.invokeAgent(
    'competitive_intelligence',
    threadId,
    'Generate a takeout campaign'
  );
  console.log('Turn 3 complete');
}
```

### With UI Context

```typescript
async function exampleWithContext() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  const result = await client.invokeAgent(
    'discovery_website_copilot',
    'ui_session_1',
    'Compare Splunk and Elasticsearch from our perspective',
    {
      page: 'competitive',
      view: 'overview',
      selections: {
        product_id: 'datadog_npm',
        product_name: 'Datadog NPM',
        vendor_name: 'Datadog',
        category_name: 'Application Performance Management',
      },
    }
  );

  for (const msg of result.messages) {
    if (msg.type === 'ai') {
      console.log(`Response: ${msg.content}`);
    }
  }
}
```

### Error Handling

```typescript
async function exampleErrorHandling() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  try {
    const result = await client.invokeAgent(
      'competitive_intelligence',
      'session_1',
      'Find competitors to HubSpot'
    );
    console.log('Success:', result);
  } catch (error) {
    if (error instanceof Error) {
      if (error.message.includes('404')) {
        console.error('Agent not found or thread doesn\'t exist');
      } else if (error.message.includes('401')) {
        console.error('Invalid API key');
      } else if (error.message.includes('500')) {
        console.error('Server error:', error.message);
      } else {
        console.error('Error:', error.message);
      }
    }
  }
}
```

## Streaming with Reconnection Logic

```typescript
async function exampleStreamingWithReconnect() {
  const client = new CopilotAPIClient(
    'your_api_key',
    'https://api.hip.staging.hginsights.com/copilot-playground'
  );

  const maxRetries = 3;
  let retryDelay = 1000;

  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      for await (const event of client.streamAgent(
        'competitive_intelligence',
        'session_1',
        'Generate campaign for Splunk users'
      )) {
        if (event.metadata.error) {
          console.error(`Error: ${event.metadata.error}`);
          break;
        }

        const content = event.event.content || '';
        if (content) {
          process.stdout.write(content);
        }
      }

      break; // Success, exit retry loop
    } catch (error) {
      if (attempt < maxRetries - 1) {
        console.log(`\nConnection failed, retrying in ${retryDelay}ms...`);
        await new Promise(resolve => setTimeout(resolve, retryDelay));
        retryDelay *= 2; // Exponential backoff
      } else {
        console.error(`\nFailed after ${maxRetries} attempts:`, error);
      }
    }
  }
}
```

## Browser EventSource Alternative

For browsers that support EventSource:

```typescript
function streamWithEventSource(
  baseUrl: string,
  apiKey: string,
  agentAlias: string,
  threadId: string,
  message: string,
  onEvent: (event: StreamEvent) => void,
  onError: (error: Error) => void
) {
  // Note: EventSource doesn't support POST, so this is a simplified example
  // In practice, you'd need server-side support for GET streaming or use fetch
  
  const url = `${baseUrl}/api/v1/agents/${agentAlias}/threads/${threadId}/stream`;
  
  // EventSource alternative approach
  fetch(url, {
    method: 'POST',
    headers: {
      'x-api-key': apiKey,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message }),
  }).then(response => {
    const reader = response.body!.getReader();
    const decoder = new TextDecoder();

    function read() {
      reader.read().then(({ done, value }) => {
        if (done) return;

        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');

        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const event = JSON.parse(line.slice(6));
              onEvent(event);
            } catch (err) {
              onError(new Error(`Failed to parse event: ${line}`));
            }
          }
        }

        read();
      }).catch(onError);
    }

    read();
  }).catch(onError);
}
```

## Testing

```typescript
import { describe, it, expect, vi } from 'vitest';

describe('CopilotAPIClient', () => {
  it('should list agents', async () => {
    global.fetch = vi.fn(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({
          agents: [{ alias: 'competitive_intelligence' }],
          count: 1,
        }),
      } as Response)
    );

    const client = new CopilotAPIClient('test_key', 'http://localhost:8000');
    const result = await client.listAgents();

    expect(result.count).toBe(1);
  });

  it('should invoke agent', async () => {
    global.fetch = vi.fn(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({
          messages: [
            { type: 'human', content: 'Test' },
            { type: 'ai', content: 'Response' },
          ],
        }),
      } as Response)
    );

    const client = new CopilotAPIClient('test_key', 'http://localhost:8000');
    const result = await client.invokeAgent(
      'competitive_intelligence',
      'test_thread',
      'Test message'
    );

    expect(result.messages).toHaveLength(2);
  });
});
```

## React Integration

For React hooks, components, and examples, see [TYPESCRIPT_REACT.md](TYPESCRIPT_REACT.md).
