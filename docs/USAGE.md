# Usage Guide — AgentOS v8.0.0

## Quick Start (7 Steps)

### 1. Configure

```bash
cp .env.example .env
# Edit .env with your API keys
```

### 2. Launch

```bash
docker compose up -d
```

### 3. Verify Health

```bash
curl http://localhost:8000/health
# → {"api":"ok","database":"ok","redis":"ok","ollama":"ok","version":"8.0.0"}
```

### 4. Run a Workflow

```bash
curl -X POST http://localhost:8000/api/v1/run \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Create a landing page for a SaaS product"}'
```

### 5. Create a Plan

```bash
curl -X POST http://localhost:8000/api/v1/plan \
  -H "Content-Type: application/json" \
  -d '{"goal": "Build an e-commerce site with Stripe payments"}'
```

### 6. Check the Kanban Board

```bash
curl http://localhost:8000/api/v1/kanban/default
```

### 7. View Pulse Dashboard

```bash
curl http://localhost:8000/api/v1/pulse/default
```

### Flow Diagram

```
User Prompt → @Planner → Orchestrator → Domain Agents → @Verifier → Output
                    ↓                        ↓
              Structured Plan         Kanban Board
              (phases, tasks)         (6 columns)
                                          ↓
                                    Pulse Dashboard
                                    (real-time metrics)
```

## Agent Examples

### DevAgent — Code Generation

**Trigger prompt:**
```
Create a FastAPI REST API with CRUD endpoints for a User model,
including JWT authentication and PostgreSQL database.
```

**Expected behavior:**
- @Planner creates a structured plan with phases: schema, routes, auth, tests
- @DevAgent scaffolds the project, writes code, creates tests
- @Verifier validates types, coverage, security
- Kanban tracks progress across columns

### ContentAgent — Content Creation

**Trigger prompt:**
```
Write 5 SEO-optimized blog post outlines about AI agent orchestration,
including meta descriptions and target keywords.
```

**Expected behavior:**
- ContentAgent generates outlines with SEO metadata
- Uses GPT-4o for high-quality content generation
- Can generate images via Replicate integration

### MarketingAgent — Growth

**Trigger prompt:**
```
Create an email campaign for our new AI product launch,
including subject lines, body copy, and A/B test variants.
```

**Expected behavior:**
- MarketingAgent designs the campaign strategy
- Generates email variants with A/B testing
- Tracks analytics and conversion metrics

### CommerceAgent — E-commerce

**Trigger prompt:**
```
Set up a product catalog with 3 tiers (Basic, Pro, Enterprise),
Stripe payment integration, and a FAQ chatbot.
```

**Expected behavior:**
- CommerceAgent configures pricing tiers
- Integrates Stripe checkout flow
- Creates FAQ entries for the chatbot

## Kanban Board

The Kanban board has 6 columns: `backlog`, `todo`, `in_progress`, `review`, `testing`, `done`.

### Add a Card

```bash
curl -X POST http://localhost:8000/api/v1/kanban/default/cards \
  -H "Content-Type: application/json" \
  -d '{"title": "Implement user auth", "column": "todo", "priority": 8}'
```

### Move a Card

```bash
curl -X PUT http://localhost:8000/api/v1/kanban/default/move \
  -H "Content-Type: application/json" \
  -d '{"card_id": "card-uuid", "to_column": "in_progress"}'
```

### Delete a Card

```bash
curl -X DELETE http://localhost:8000/api/v1/kanban/default/cards/card-uuid
```

## Pulse Dashboard

The Pulse dashboard shows real-time metrics:

- **Agent Activity**: Which agents are currently running
- **Task Timeline**: Recent task completions with durations
- **Error Rate**: Failed vs successful tasks
- **Model Usage**: Which LLM models are being used

```bash
curl http://localhost:8000/api/v1/pulse/default
curl http://localhost:8000/api/v1/pulse/default/timeline
```

## Human-in-the-Loop (HITL)

When an agent encounters a critical action (deploy, publish, charge), it pauses for human approval.

### View Pending Approvals

```bash
curl http://localhost:8000/api/v1/hitl/pending
```

### Approve

```bash
curl -X POST http://localhost:8000/api/v1/hitl/approve \
  -H "Content-Type: application/json" \
  -d '{"action_id": "action-uuid"}'
```

### Reject

```bash
curl -X POST http://localhost:8000/api/v1/hitl/reject \
  -H "Content-Type: application/json" \
  -d '{"action_id": "action-uuid", "reason": "Not ready for production"}'
```

## Model Discovery & Free Models

AgentOS automatically discovers free models from OpenRouter and routes to the best one for each task type.

### View Discovered Models

```bash
# CLI report
uv run python scripts/discover_models.py --report

# API catalog
curl http://localhost:8000/api/v1/llm/models/catalog \
  -H "Authorization: Bearer $TOKEN"
```

### WorkType Categories

| WorkType | Description | Example Models |
|----------|-------------|----------------|
| `code_gen` | Code generation | qwen-coder, deepseek-coder |
| `code_agent` | Agentic coding | models with tool support |
| `reasoning` | Complex reasoning | deepseek-r1, qwq |
| `content` | Text generation | llama-instruct, mistral |
| `fast` | Low-latency | phi, mini, flash models |
| `multimodal` | Vision + text | gemini, llava, pixtral |
| `debug` | Debugging | deepseek, qwen-coder |
| `general` | Default fallback | nvidia, nous models |

## Intelligence Engine

AgentOS learns from every task execution.

### Episodic Memories

Every task creates a memory record with outcome, quality score, and strategy used:

```bash
curl http://localhost:8000/api/v1/intelligence/memories/default
```

### Skills

Successful patterns are auto-extracted as reusable skills:

```bash
curl http://localhost:8000/api/v1/intelligence/skills/default
```

### Knowledge Base

Domain knowledge is accumulated over time:

```bash
curl http://localhost:8000/api/v1/intelligence/knowledge/default
```

### Self-Reflection

Periodically (every 10 tasks or nightly at 2am), the system analyzes its own performance:

```bash
# Manual trigger
curl -X POST http://localhost:8000/api/v1/intelligence/reflect/default

# View reports
curl http://localhost:8000/api/v1/intelligence/reflect/default/reports
```

## FAQ

### "Port already in use"

Change the port in `.env`:
```bash
AGENTOS_API_PORT=8001  # instead of 8000
```

### "Ollama not responding"

Ollama is optional. The system falls back to OpenRouter free models. To use Ollama locally:
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh
# Pull a model
ollama pull qwen2.5-coder:7b
```

### "Rate limit OpenRouter reached"

The Smart LLM Router automatically rotates to the next available model. Check rotation status:
```bash
curl http://localhost:8000/api/v1/llm/models/rotation/status
```

### "Database connection refused"

Ensure PostgreSQL is running:
```bash
docker compose ps postgres
docker compose logs postgres
```

### "Tests failing"

Run the full validation suite:
```bash
uv run ruff check app/ --fix && uv run ruff format app/
uv run mypy app/ --strict --exclude="tests/"
uv run pytest app/tests/ --cov=app --cov-fail-under=100 -v
```
