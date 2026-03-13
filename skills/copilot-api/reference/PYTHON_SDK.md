# Python SDK Integration

## Contents
- Installation and Setup
- Complete Client Implementation
- Usage Examples (list agents, invoke, streaming, multi-turn, context, error handling)
- Advanced Patterns (async client with aiohttp)
- Testing (unit tests with mocks)

## Installation

```bash
pip install requests  # For HTTP requests
```

## Complete Client Implementation

```python
import requests
import json
from typing import Optional, Dict, Any, Generator


class CopilotAPIClient:
    """Client for Copilot API with full error handling and streaming support."""
    
    def __init__(self, api_key: str, base_url: str):
        """
        Initialize client.
        
        Args:
            api_key: Your API key
            base_url: Base URL (staging or local)
        """
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.headers = {
            'x-api-key': api_key,
            'Content-Type': 'application/json'
        }
    
    def list_agents(self) -> Dict[str, Any]:
        """List all available agents."""
        url = f"{self.base_url}/api/v1/agents"
        response = requests.get(url, headers={'x-api-key': self.api_key})
        response.raise_for_status()
        return response.json()
    
    def get_thread(self, agent_alias: str, thread_id: str) -> Dict[str, Any]:
        """Retrieve thread state."""
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/threads/{thread_id}"
        response = requests.get(url, headers={'x-api-key': self.api_key})
        response.raise_for_status()
        return response.json()
    
    def invoke_agent(
        self,
        agent_alias: str,
        thread_id: str,
        message: str,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Invoke agent synchronously (blocking).
        
        Args:
            agent_alias: Agent identifier
            thread_id: Thread ID for persistence
            message: User query or instruction
            context: Optional UI context
            
        Returns:
            Response with messages array
        """
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/threads/{thread_id}/invoke"
        
        payload = {'message': message}
        if context:
            payload['context'] = context
        
        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()
    
    def stream_agent(
        self,
        agent_alias: str,
        thread_id: str,
        message: str,
        context: Optional[Dict[str, Any]] = None
    ) -> Generator[Dict[str, Any], None, None]:
        """
        Stream agent responses using SSE.
        
        Args:
            agent_alias: Agent identifier
            thread_id: Thread ID for persistence
            message: User query
            context: Optional UI context
            
        Yields:
            Event dictionaries with 'event' and 'metadata' keys
        """
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/threads/{thread_id}/stream"
        
        payload = {'message': message}
        if context:
            payload['context'] = context
        
        response = requests.post(
            url,
            headers=self.headers,
            json=payload,
            stream=True
        )
        response.raise_for_status()
        
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8')
                if line_str.startswith('data: '):
                    data = json.loads(line_str[6:])
                    yield data
    
    def health_check(self, agent_alias: str) -> Dict[str, Any]:
        """Check agent health."""
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/health"
        response = requests.get(url, headers={'x-api-key': self.api_key})
        response.raise_for_status()
        return response.json()


# Usage Examples

def example_list_agents():
    """List all agents."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    agents = client.list_agents()
    print(f"Available agents: {agents['count']}")
    for agent in agents['agents']:
        print(f"  - {agent['alias']}: {agent['description']}")


def example_invoke_blocking():
    """Invoke agent and get complete response."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    result = client.invoke_agent(
        agent_alias="competitive_intelligence",
        thread_id="analysis_session_1",
        message="Find competitors to HubSpot CRM"
    )
    
    # Extract AI response
    for msg in result['messages']:
        if msg['type'] == 'ai':
            print(f"AI: {msg['content']}")


def example_streaming():
    """Stream agent responses in real-time."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    print("Streaming response: ", end='', flush=True)
    for event in client.stream_agent(
        agent_alias="competitive_intelligence",
        thread_id="stream_session_1",
        message="Analyze Datadog vs Splunk using TrustRadius reviews"
    ):
        # Check for errors
        if event.get('metadata', {}).get('error'):
            print(f"\nError: {event['metadata']['error']}")
            break
        
        # Print content as it arrives
        content = event.get('event', {}).get('content', '')
        if content:
            print(content, end='', flush=True)
    
    print()  # New line at end


def example_multi_turn():
    """Multi-turn conversation with thread persistence."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    thread_id = "conversation_123"
    
    # Turn 1
    result1 = client.invoke_agent(
        agent_alias="competitive_intelligence",
        thread_id=thread_id,
        message="Get TrustRadius reviews for Datadog"
    )
    print("Turn 1 complete")
    
    # Turn 2 (agent remembers context)
    result2 = client.invoke_agent(
        agent_alias="competitive_intelligence",
        thread_id=thread_id,
        message="Now compare it with Splunk"
    )
    print("Turn 2 complete")
    
    # Turn 3 (uses previous analysis)
    result3 = client.invoke_agent(
        agent_alias="competitive_intelligence",
        thread_id=thread_id,
        message="Generate a takeout campaign"
    )
    print("Turn 3 complete")


def example_with_context():
    """Use discovery_website_copilot with UI context."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    result = client.invoke_agent(
        agent_alias="discovery_website_copilot",
        thread_id="ui_session_1",
        message="Compare Splunk and Elasticsearch from our perspective",
        context={
            "page": "competitive",
            "view": "overview",
            "selections": {
                "product_id": "datadog_npm",
                "product_name": "Datadog NPM",
                "vendor_name": "Datadog",
                "category_name": "Application Performance Management"
            }
        }
    )
    
    for msg in result['messages']:
        if msg['type'] == 'ai':
            print(f"Response: {msg['content']}")


def example_error_handling():
    """Proper error handling."""
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    try:
        result = client.invoke_agent(
            agent_alias="competitive_intelligence",
            thread_id="session_1",
            message="Find competitors to HubSpot"
        )
        print("Success:", result)
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print("Agent not found or thread doesn't exist")
        elif e.response.status_code == 401:
            print("Invalid API key")
        elif e.response.status_code == 500:
            print("Server error:", e.response.text)
        else:
            print(f"HTTP error: {e}")
            
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")


def example_streaming_with_reconnect():
    """Streaming with reconnection logic."""
    import time
    
    client = CopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    max_retries = 3
    retry_delay = 1
    
    for attempt in range(max_retries):
        try:
            for event in client.stream_agent(
                agent_alias="competitive_intelligence",
                thread_id="session_1",
                message="Generate campaign for Splunk users"
            ):
                if event.get('metadata', {}).get('error'):
                    print(f"Error: {event['metadata']['error']}")
                    break
                
                content = event.get('event', {}).get('content', '')
                if content:
                    print(content, end='', flush=True)
            
            break  # Success, exit retry loop
            
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                print(f"\nConnection failed, retrying in {retry_delay}s...")
                time.sleep(retry_delay)
                retry_delay *= 2  # Exponential backoff
            else:
                print(f"\nFailed after {max_retries} attempts: {e}")


if __name__ == "__main__":
    # Run examples
    example_list_agents()
    example_invoke_blocking()
    example_streaming()
    example_multi_turn()
    example_with_context()
    example_error_handling()
```

## Advanced Patterns

### Async Client with aiohttp

```python
import aiohttp
import asyncio
import json


class AsyncCopilotAPIClient:
    """Async client for Copilot API."""
    
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.headers = {
            'x-api-key': api_key,
            'Content-Type': 'application/json'
        }
    
    async def invoke_agent(
        self,
        agent_alias: str,
        thread_id: str,
        message: str,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Async invoke agent."""
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/threads/{thread_id}/invoke"
        
        payload = {'message': message}
        if context:
            payload['context'] = context
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=payload) as response:
                response.raise_for_status()
                return await response.json()
    
    async def stream_agent(
        self,
        agent_alias: str,
        thread_id: str,
        message: str,
        context: Optional[Dict[str, Any]] = None
    ):
        """Async stream agent responses."""
        url = f"{self.base_url}/api/v1/agents/{agent_alias}/threads/{thread_id}/stream"
        
        payload = {'message': message}
        if context:
            payload['context'] = context
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=payload) as response:
                response.raise_for_status()
                
                async for line in response.content:
                    line_str = line.decode('utf-8').strip()
                    if line_str.startswith('data: '):
                        data = json.loads(line_str[6:])
                        yield data


# Usage
async def async_example():
    client = AsyncCopilotAPIClient(
        api_key="your_api_key",
        base_url="https://api.hip.staging.hginsights.com/copilot-playground"
    )
    
    result = await client.invoke_agent(
        agent_alias="competitive_intelligence",
        thread_id="session_1",
        message="Find competitors to HubSpot"
    )
    
    print(result)


# Run async
# asyncio.run(async_example())
```

## Testing

```python
import unittest
from unittest.mock import Mock, patch


class TestCopilotAPIClient(unittest.TestCase):
    
    def setUp(self):
        self.client = CopilotAPIClient(
            api_key="test_key",
            base_url="http://localhost:8000/copilot-playground"
        )
    
    @patch('requests.get')
    def test_list_agents(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "agents": [{"alias": "competitive_intelligence"}],
            "count": 1
        }
        mock_get.return_value = mock_response
        
        result = self.client.list_agents()
        
        self.assertEqual(result['count'], 1)
        mock_get.assert_called_once()
    
    @patch('requests.post')
    def test_invoke_agent(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {
            "messages": [
                {"type": "human", "content": "Test"},
                {"type": "ai", "content": "Response"}
            ]
        }
        mock_post.return_value = mock_response
        
        result = self.client.invoke_agent(
            agent_alias="competitive_intelligence",
            thread_id="test_thread",
            message="Test message"
        )
        
        self.assertEqual(len(result['messages']), 2)


if __name__ == '__main__':
    unittest.main()
```

