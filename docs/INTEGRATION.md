# Integration Guide — AgentOS v8.0.0

## OpenRouter API Key Setup

1. Go to [openrouter.ai/keys](https://openrouter.ai/keys)
2. Create a new API key
3. Add it to `.env`:
   ```
   OPENROUTER_API_KEY=sk-or-v1-your-key-here
   ```
4. The Smart LLM Router will automatically discover and route to the best free models

## Authentication

### Obtain a JWT Token

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepass"}'

# Login
TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepass"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['access_token'])")

echo $TOKEN
```

### Use the Token

```bash
curl http://localhost:8000/api/v1/kanban/default \
  -H "Authorization: Bearer $TOKEN"
```

## API Usage Examples

### Run a Workflow (curl)

```bash
curl -X POST http://localhost:8000/api/v1/run \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"prompt": "Create a REST API for user management"}'
```

### Run a Workflow (Python httpx)

```python
import httpx

BASE = "http://localhost:8000"
TOKEN = "your-jwt-token"

async with httpx.AsyncClient(base_url=BASE) as client:
    # Run a workflow
    resp = await client.post(
        "/api/v1/run",
        json={"prompt": "Create a REST API for user management"},
        headers={"Authorization": f"Bearer {TOKEN}"},
    )
    print(resp.json())

    # Create a plan
    resp = await client.post(
        "/api/v1/plan",
        json={"goal": "Build an e-commerce site with Stripe payments"},
        headers={"Authorization": f"Bearer {TOKEN}"},
    )
    print(resp.json())

    # Verify code
    resp = await client.post(
        "/api/v1/verify",
        json={"task": "Add authentication", "code_changes": []},
        headers={"Authorization": f"Bearer {TOKEN}"},
    )
    print(resp.json())
```

## CI/CD Integration

### GitHub Actions Example

```yaml
- name: Run AgentOS Workflow
  run: |
    curl -X POST https://your-agentos-instance.com/api/v1/run \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer ${{ secrets.AGENTOS_TOKEN }}" \
      -d '{"prompt": "${{ github.event.head_commit.message }}"}'
```

### Bash Script Example

```bash
#!/bin/bash
AGENTOS_URL="http://localhost:8000"
TOKEN="$1"
PROMPT="$2"

RESPONSE=$(curl -s -X POST "$AGENTOS_URL/api/v1/run" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d "{\"prompt\": \"$PROMPT\"}")

SESSION_ID=$(echo $RESPONSE | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['session_id'])")
echo "Session: $SESSION_ID"
```

## MCP Server Integration

Register an external MCP tool server:

```bash
curl -X POST http://localhost:8000/api/v1/mcp/register \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "name": "my-tools",
    "url": "http://localhost:8080/mcp",
    "tools": ["search", "analyze", "transform"]
  }'
```

Call an MCP tool:

```bash
curl -X POST http://localhost:8000/api/v1/mcp/my-tools/call/search \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"query": "find all API endpoints"}'
```

## Custom Sub-Agents

Create a markdown file at `~/.agentos/subagents/my-agent.md`:

```markdown
---
name: MyCustomAgent
description: Handles custom business logic
trigger_patterns:
  - "process order"
  - "validate payment"
  - "check inventory"
tools:
  - database_query
  - api_call
---

You are a specialized business logic agent.
When a task matches your trigger patterns, follow these steps:

1. Parse the input data
2. Validate against business rules
3. Execute the operation
4. Return structured results
```

## Model Discovery

### View Discovered Models

```bash
# View the full catalog
uv run python scripts/discover_models.py --report

# Health check top models per WorkType
uv run python scripts/discover_models.py --health

# Manual sync from API
curl -X POST http://localhost:8000/api/v1/llm/models/sync \
  -H "Authorization: Bearer $ADMIN_TOKEN"
```

### View Rotation Status

```bash
curl http://localhost:8000/api/v1/llm/models/rotation/status \
  -H "Authorization: Bearer $TOKEN"
```

## Slack Notifications

Configure in `.env`:

```bash
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
```

Test:

```bash
curl -X POST http://localhost:8000/api/v1/notify/test \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"channel": "slack", "message": "Hello from AgentOS!"}'
```

## Intelligence Engine

### View Episodic Memories

```bash
curl http://localhost:8000/api/v1/intelligence/memories/default \
  -H "Authorization: Bearer $TOKEN"
```

### View Skills

```bash
curl http://localhost:8000/api/v1/intelligence/skills/default \
  -H "Authorization: Bearer $TOKEN"
```

### Trigger Self-Reflection

```bash
curl -X POST http://localhost:8000/api/v1/intelligence/reflect/default \
  -H "Authorization: Bearer $TOKEN"
```
