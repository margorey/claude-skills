# React Integration for Copilot API

## Contents
- React Hooks (useCopilotAgent, useAgentStream)
- Component Examples
- Streaming Chat Interface
- Context Management
- Error Handling
- Testing with React Testing Library

## React Hooks

### useCopilotAgent Hook

```typescript
import { useState } from 'react';
import { CopilotAPIClient, AgentContext, StreamEvent } from './client';

function useCopilotAgent(agentAlias: string, threadId: string) {
  const [client] = useState(() => new CopilotAPIClient(
    process.env.REACT_APP_API_KEY!,
    process.env.REACT_APP_BASE_URL!
  ));
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const invoke = async (message: string, context?: AgentContext) => {
    setLoading(true);
    setError(null);
    
    try {
      const result = await client.invokeAgent(agentAlias, threadId, message, context);
      return result;
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Unknown error';
      setError(errorMsg);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const stream = async function* (message: string, context?: AgentContext) {
    setLoading(true);
    setError(null);
    
    try {
      for await (const event of client.streamAgent(agentAlias, threadId, message, context)) {
        yield event;
      }
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Unknown error';
      setError(errorMsg);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return { invoke, stream, loading, error };
}

export { useCopilotAgent };
```

## Component Examples

### Basic Chat Component

```typescript
import React, { useState } from 'react';
import { useCopilotAgent } from './hooks';

function CompetitiveAnalysisChat() {
  const { invoke, loading, error } = useCopilotAgent(
    'competitive_intelligence',
    'chat_session_1'
  );
  const [messages, setMessages] = useState<Array<{ role: string; content: string }>>([]);
  const [input, setInput] = useState('');

  const handleSend = async () => {
    if (!input.trim()) return;

    // Add user message
    setMessages(prev => [...prev, { role: 'user', content: input }]);
    setInput('');

    // Get AI response
    const result = await invoke(input);
    const aiMessage = result.messages.find(m => m.type === 'ai');
    if (aiMessage) {
      setMessages(prev => [...prev, { role: 'ai', content: aiMessage.content }]);
    }
  };

  return (
    <div className="chat-container">
      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {loading && <div className="loading">Thinking...</div>}
        {error && <div className="error">{error}</div>}
      </div>
      
      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Ask about competitors..."
          disabled={loading}
        />
        <button onClick={handleSend} disabled={loading}>
          Send
        </button>
      </div>
    </div>
  );
}

export default CompetitiveAnalysisChat;
```

### Streaming Chat Component

```typescript
import React, { useState } from 'react';
import { useCopilotAgent } from './hooks';

function StreamingChatComponent() {
  const { stream, loading, error } = useCopilotAgent(
    'competitive_intelligence',
    'stream_session_1'
  );
  const [messages, setMessages] = useState<Array<{ role: string; content: string }>>([]);
  const [streamingContent, setStreamingContent] = useState('');
  const [input, setInput] = useState('');

  const handleStream = async () => {
    if (!input.trim()) return;

    // Add user message
    setMessages(prev => [...prev, { role: 'user', content: input }]);
    setInput('');
    setStreamingContent('');

    // Stream AI response
    try {
      for await (const event of stream(input)) {
        if (event.metadata.error) {
          console.error('Stream error:', event.metadata.error);
          break;
        }
        
        const content = event.event.content || '';
        setStreamingContent(prev => prev + content);
      }

      // Move streaming content to messages
      setMessages(prev => [...prev, { role: 'ai', content: streamingContent }]);
      setStreamingContent('');
    } catch (err) {
      console.error('Streaming failed:', err);
    }
  };

  return (
    <div className="streaming-chat">
      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {streamingContent && (
          <div className="message ai streaming">
            {streamingContent}
            <span className="cursor">▊</span>
          </div>
        )}
        {error && <div className="error">{error}</div>}
      </div>
      
      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleStream()}
          placeholder="Ask about competitors..."
          disabled={loading}
        />
        <button onClick={handleStream} disabled={loading}>
          {loading ? 'Streaming...' : 'Send'}
        </button>
      </div>
    </div>
  );
}

export default StreamingChatComponent;
```

### Component with UI Context

```typescript
import React, { useState } from 'react';
import { useCopilotAgent } from './hooks';
import { AgentContext } from './client';

interface Product {
  product_id: string;
  product_name: string;
  vendor_name: string;
  category_name: string;
}

function ContextualChatComponent() {
  const [selectedProduct, setSelectedProduct] = useState<Product>({
    product_id: 'datadog_npm',
    product_name: 'Datadog NPM',
    vendor_name: 'Datadog',
    category_name: 'Application Performance Management',
  });

  const { invoke, loading, error } = useCopilotAgent(
    'discovery_website_copilot',
    'contextual_session_1'
  );

  const [messages, setMessages] = useState<Array<{ role: string; content: string }>>([]);
  const [input, setInput] = useState('');

  const handleSendWithContext = async () => {
    if (!input.trim()) return;

    const context: AgentContext = {
      page: 'competitive',
      view: 'overview',
      selections: {
        product_id: selectedProduct.product_id,
        product_name: selectedProduct.product_name,
        vendor_name: selectedProduct.vendor_name,
        category_name: selectedProduct.category_name,
      },
    };

    setMessages(prev => [...prev, { role: 'user', content: input }]);
    setInput('');

    const result = await invoke(input, context);
    const aiMessage = result.messages.find(m => m.type === 'ai');
    if (aiMessage) {
      setMessages(prev => [...prev, { role: 'ai', content: aiMessage.content }]);
    }
  };

  return (
    <div className="contextual-chat">
      <div className="product-selector">
        <h3>Selected Product: {selectedProduct.product_name}</h3>
        <select 
          value={selectedProduct.product_id}
          onChange={(e) => {
            // Update selected product (simplified)
            const newProduct = { ...selectedProduct, product_id: e.target.value };
            setSelectedProduct(newProduct);
          }}
        >
          <option value="datadog_npm">Datadog NPM</option>
          <option value="splunk">Splunk</option>
          <option value="elasticsearch">Elasticsearch</option>
        </select>
      </div>

      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {loading && <div className="loading">Analyzing...</div>}
        {error && <div className="error">{error}</div>}
      </div>
      
      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSendWithContext()}
          placeholder="Ask about this product..."
          disabled={loading}
        />
        <button onClick={handleSendWithContext} disabled={loading}>
          Send with Context
        </button>
      </div>
    </div>
  );
}

export default ContextualChatComponent;
```

## Advanced Patterns

### Multi-Agent Coordinator Component

```typescript
import React, { useState } from 'react';
import { useCopilotAgent } from './hooks';

function MultiAgentCoordinator() {
  const ciAgent = useCopilotAgent('competitive_intelligence', 'ci_thread_1');
  const tamAgent = useCopilotAgent('tam_specialist', 'tam_thread_1');
  const samAgent = useCopilotAgent('sam_specialist', 'sam_thread_1');

  const [activeAgent, setActiveAgent] = useState<'ci' | 'tam' | 'sam'>('ci');
  const [messages, setMessages] = useState<Record<string, Array<{ role: string; content: string }>>>({
    ci: [],
    tam: [],
    sam: [],
  });
  const [input, setInput] = useState('');

  const handleSend = async () => {
    if (!input.trim()) return;

    const agent = activeAgent === 'ci' ? ciAgent : 
                  activeAgent === 'tam' ? tamAgent : samAgent;

    setMessages(prev => ({
      ...prev,
      [activeAgent]: [...prev[activeAgent], { role: 'user', content: input }],
    }));
    setInput('');

    const result = await agent.invoke(input);
    const aiMessage = result.messages.find(m => m.type === 'ai');
    if (aiMessage) {
      setMessages(prev => ({
        ...prev,
        [activeAgent]: [...prev[activeAgent], { role: 'ai', content: aiMessage.content }],
      }));
    }
  };

  const currentAgent = activeAgent === 'ci' ? ciAgent :
                       activeAgent === 'tam' ? tamAgent : samAgent;

  return (
    <div className="multi-agent">
      <div className="agent-selector">
        <button 
          className={activeAgent === 'ci' ? 'active' : ''}
          onClick={() => setActiveAgent('ci')}
        >
          Competitive Intelligence
        </button>
        <button 
          className={activeAgent === 'tam' ? 'active' : ''}
          onClick={() => setActiveAgent('tam')}
        >
          TAM Specialist
        </button>
        <button 
          className={activeAgent === 'sam' ? 'active' : ''}
          onClick={() => setActiveAgent('sam')}
        >
          SAM Specialist
        </button>
      </div>

      <div className="messages">
        {messages[activeAgent].map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {currentAgent.loading && <div className="loading">Thinking...</div>}
        {currentAgent.error && <div className="error">{currentAgent.error}</div>}
      </div>
      
      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          placeholder={`Ask ${activeAgent.toUpperCase()} agent...`}
          disabled={currentAgent.loading}
        />
        <button onClick={handleSend} disabled={currentAgent.loading}>
          Send
        </button>
      </div>
    </div>
  );
}

export default MultiAgentCoordinator;
```

## Testing with React Testing Library

```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { vi } from 'vitest';
import CompetitiveAnalysisChat from './CompetitiveAnalysisChat';

// Mock the CopilotAPIClient
vi.mock('./client', () => ({
  CopilotAPIClient: vi.fn().mockImplementation(() => ({
    invokeAgent: vi.fn().mockResolvedValue({
      messages: [
        { type: 'human', content: 'Test query' },
        { type: 'ai', content: 'Test response' },
      ],
    }),
  })),
}));

describe('CompetitiveAnalysisChat', () => {
  it('renders chat interface', () => {
    render(<CompetitiveAnalysisChat />);
    expect(screen.getByPlaceholderText('Ask about competitors...')).toBeInTheDocument();
  });

  it('sends message and displays response', async () => {
    render(<CompetitiveAnalysisChat />);
    
    const input = screen.getByPlaceholderText('Ask about competitors...');
    const button = screen.getByText('Send');

    fireEvent.change(input, { target: { value: 'Find competitors to HubSpot' } });
    fireEvent.click(button);

    await waitFor(() => {
      expect(screen.getByText('Find competitors to HubSpot')).toBeInTheDocument();
      expect(screen.getByText('Test response')).toBeInTheDocument();
    });
  });

  it('shows loading state', async () => {
    render(<CompetitiveAnalysisChat />);
    
    const input = screen.getByPlaceholderText('Ask about competitors...');
    const button = screen.getByText('Send');

    fireEvent.change(input, { target: { value: 'Test' } });
    fireEvent.click(button);

    expect(screen.getByText('Thinking...')).toBeInTheDocument();
  });
});
```

## CSS Styling Example

```css
.chat-container {
  display: flex;
  flex-direction: column;
  height: 600px;
  max-width: 800px;
  border: 1px solid #ccc;
  border-radius: 8px;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
}

.message {
  margin-bottom: 12px;
  padding: 12px;
  border-radius: 8px;
  max-width: 80%;
}

.message.user {
  background: #007bff;
  color: white;
  margin-left: auto;
  text-align: right;
}

.message.ai {
  background: #f0f0f0;
  color: #333;
}

.message.ai.streaming {
  background: #e8f4f8;
}

.cursor {
  animation: blink 1s infinite;
}

@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}

.loading {
  color: #666;
  font-style: italic;
}

.error {
  background: #fee;
  color: #c00;
  padding: 8px;
  border-radius: 4px;
}

.input-area {
  display: flex;
  padding: 16px;
  border-top: 1px solid #ccc;
}

.input-area input {
  flex: 1;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
  margin-right: 8px;
}

.input-area button {
  padding: 8px 16px;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.input-area button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
```

## Back to Core SDK

For core TypeScript/JavaScript client implementation and non-React usage, see [TYPESCRIPT_SDK.md](TYPESCRIPT_SDK.md).

