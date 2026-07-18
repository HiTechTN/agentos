# Architecture — AgentOS v8.0.0

## System Overview

AgentOS is a multi-agent AI orchestration system built on:
- **Python 3.13** + **FastAPI** (async API server)
- **LangGraph** (state machine orchestration)
- **PostgreSQL 17** + **pgvector** (persistence + vector search)
- **Redis 7** (caching + rate limiting)
- **Docker Compose** (10-service architecture)

### Service Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          Caddy (TLS)                                │
│                       :80 / :443                                    │
├──────────────────────────┬──────────────────────────────────────────┤
│     app :8000            │         web :3000                        │
│   FastAPI Orchestrator   │     Next.js Dashboard                    │
│                          │     (Chat, Kanban, Pulse, Admin)         │
├──────────────────────────┴──────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                    Agent Layer                                │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐        │   │
│  │  │@Planner  │ │@Verifier │ │@Explorer │ │@CodeRev. │        │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘        │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐        │   │
│  │  │@DevAgent │ │@Content  │ │@Marketing│ │@Commerce │        │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘        │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                  Intelligence Engine                          │   │
│  │  EpisodicMemory → SkillsRegistry → KnowledgeBase             │   │
│  │  → SelfReflectionEngine → ContextEnricher                    │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                  Smart LLM Router                             │   │
│  │  ModelDiscoveryEngine → RotationEngine → SmartLLMRouter      │   │
│  │  (Dynamic catalog + Static fallback + Ollama + Degraded)     │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  postgres:5432    redis:6379    ollama:11434    jaeger:4318         │
│  (pgvector)       (AOF)         (local LLM)    (tracing)           │
│                                                                     │
│  minio:9000       mailhog:8025                                     │
│  (S3 storage)     (email preview)                                  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

## Module Architecture

### app/main.py — FastAPI Application

Entry point. Configures:
- CORS middleware
- RequestID middleware (X-Request-ID in every response)
- Rate limiting via slowapi
- Optional JWT auth middleware
- All route modules (admin, auth, workflow, llm, models, intelligence, etc.)
- WebSocket log streaming
- Health endpoint (DB + Redis + Ollama checks)

### app/agents/ — Agent Implementations

| File | Role |
|------|------|
| `base.py` | Abstract BaseAgent with HITL, LLM fallback, system prompt building |
| `dev.py` | DevAgent: scaffold, test, lint, deploy, CI/CD |
| `content.py` | ContentAgent: SEO copy, images (Replicate), CMS, calendar |
| `marketing.py` | MarketingAgent: segments, campaigns, ads, reports |
| `commerce.py` | CommerceAgent: catalog, pricing, Stripe checkout, FAQ |
| `sub_agent.py` | Sub-agent system with auto-routing (@Planner, @Verifier, @Explorer, @CodeReviewer) |
| `rules.py` | AGENTS.md rule system with auto-init |

### app/workflow/ — Orchestration

| File | Role |
|------|------|
| `planner.py` | Plan Mode — structured plan output (phases, tasks, risks, dependencies) |
| `verifier.py` | Verify Mode — automatic code validation with JSON issue tracking |

### app/memory/ — Persistence Layer

| File | Role |
|------|------|
| `vector_store.py` | pgvector 768d embeddings + JSON fallback |
| `cache.py` | Redis + local dict fallback (tiered TTL) |
| `session.py` | Session persistence + fallback |
| `workspace.py` | Multi-tenant workspace manager |
| `episodic.py` | EpisodicMemory — stores every task execution for future learning |
| `knowledge.py` | KnowledgeBase — cumulative domain knowledge |
| `graph_rag.py` | GraphRAG — knowledge graph extraction |

### app/learning/ — Self-Improvement

| File | Role |
|------|------|
| `reflection.py` | SelfReflectionEngine — periodic self-analysis (every 10 tasks or nightly) |
| `context_enricher.py` | ContextEnricher — auto-injects memories, skills, knowledge into agent prompts |

### app/skills/ — Skill Registry

| File | Role |
|------|------|
| `registry.py` | SkillsRegistry — auto-extracts reusable skills from successful task patterns |

### app/utils/ — Shared Utilities

| File | Role |
|------|------|
| `auth.py` | JWT authentication (create_access_token, get_current_user, require_admin) |
| `rate_limit.py` | Rate limiting via slowapi + Redis |
| `request_id.py` | X-Request-ID middleware |
| `logging.py` | JSON structured logs + secret masking + WebSocket broadcast |
| `llm_router.py` | SmartLLMRouter — routes to best free model with 4-level fallback |
| `llm_models.py` | FreeModel dataclass, WorkType enum, static FREE_MODELS catalog |
| `llm_rate_limiter.py` | In-memory rate limiter per model (20 req/min, 200 req/day) |
| `llm_cache.py` | LLM response cache (SHA256-keyed, Redis + dict) |
| `model_discovery.py` | ModelDiscoveryEngine — auto-fetches/classifies free OpenRouter models |
| `rotation_engine.py` | RotationEngine — weighted model selection with learning |
| `config_validator.py` | Startup config validation (fail-fast in production) |
| `metrics.py` | Prometheus counters, histograms, gauges |
| `telemetry.py` | OpenTelemetry spans exported to Jaeger |
| `sandbox.py` | Docker container isolation for code execution |
| `hitl_gateway.py` | Human-in-the-loop webhook + CLI approval |
| `notifications.py` | Slack + Console multi-channel broadcasts |
| `api_clients.py` | Unified LLM client (OpenRouter + Ollama + degraded) |
| `vram_manager.py` | VRAM budget management for local models |

### app/api/ — API Endpoints

| File | Role |
|------|------|
| `intelligence.py` | Intelligence Engine endpoints (memories, skills, knowledge, reflection) |

### app/routes/ — Route Modules

| File | Endpoints |
|------|-----------|
| `auth.py` | Register, login, OAuth, profile |
| `admin.py` | Settings, services, LLM models, users |
| `workflow.py` | /run, /status, /trace |
| `llm.py` | /llm/router/status, /llm/router/models |
| `models.py` | Model catalog, sync, health, disable, rotation |
| `kanban.py` | Kanban board CRUD |
| `content.py` | Content generation endpoints |
| `management.py` | Project management |
| `mcp.py` | MCP server registration and tool calls |
| `worktree.py` | Git worktree isolation |

## Plan → Code → Verify Flow

```
1. User submits prompt via API or dashboard
         ↓
2. @Planner analyzes intent, generates structured plan:
   - Phases with duration estimates
   - Tasks with dependencies and risks
   - Architecture decisions
         ↓
3. Orchestrator (LangGraph state machine) dispatches:
   - Domain agent selected based on task type
   - Sub-agents invoked for supporting tasks
   - Circuit breaker monitors for failures
         ↓
4. Agent executes with enriched context:
   - ContextEnricher adds past experiences, skills, knowledge
   - SmartLLMRouter selects best free model
   - HITL gate for critical actions
         ↓
5. @Verifier validates output:
   - Type safety, lint, coverage
   - Security audit by @CodeReviewer
   - Results logged to Kanban board
         ↓
6. Output: Deployed code / Published content / Sent campaign
```

## Smart LLM Router

### How It Works

```
Task arrives → detect_work_type(prompt, agent_name)
         ↓
   WorkType enum (CODE_GEN, CODE_AGENT, REASONING, CONTENT, FAST, etc.)
         ↓
   Query dynamic catalog (discovered_models table via RotationEngine)
         ↓ (empty or failed)
   Fallback to static FREE_MODELS catalog
         ↓ (empty or failed)
   Fallback to OpenRouter free route (openrouter/free)
         ↓ (failed)
   Fallback to Ollama local (gemma4-coder:12b)
         ↓ (failed)
   Degraded response (non-blocking)
```

### Model Selection (RotationEngine)

1. Query `discovered_models` for active models matching work_type
2. Filter: not rate-limited, error rate < 30%, latency < 8s
3. Score: `quality_score × 0.5 + rotation_weight × 0.3 + latency_score × 0.2`
4. Select from top 3 using weighted random for diversity
5. On success: +0.05 weight
6. On error: -0.20 weight
7. On 429: ban 5 min + -0.15 weight

### Auto-Discovery Pipeline

1. Fetch `https://openrouter.ai/api/v1/models`
2. Filter: `pricing.prompt == "0"` AND `pricing.completion == "0"` AND id ends with `:free`
3. Classify into WorkTypes via keyword matching + capability detection
4. Optional: benchmark latency with lightweight test
5. Upsert in `discovered_models` table
6. Disable models no longer in free list

## Intelligence Engine

### Learning Cycle

```
Every task execution:
  ↓
EpisodicMemory.record(outcome)
  ↓ (quality >= 0.7)
SkillsRegistry.extract_from_outcome() → new skill?
  ↓
KnowledgeBase.add() → new knowledge?

Every 10 tasks or nightly at 2am:
  ↓
SelfReflectionEngine.run()
  → Collect recent memories
  → LLM analyzes patterns
  → Extract skills from top successes
  → Add knowledge from discoveries
  → Record agent evolutions
  → Save reflection report

Next task execution:
  ↓
ContextEnricher.enrich()
  → Recall similar past experiences
  → Find relevant skills
  → Build knowledge context block
  → Inject into system prompt (max 2000 chars)
```

## Database Schema

### Core Tables (from migrations)

| Table | Purpose | Key Columns |
|-------|---------|-------------|
| `users` | User accounts | id, email, password_hash, role, workspace_id |
| `social_accounts` | OAuth links | provider, provider_user_id, user_id |
| `discovered_models` | Free model catalog | id (model_id), provider, work_types, rotation_weight |
| `model_rotation_log` | Selection/error history | model_id, work_type, reason, latency_ms |
| `discovery_snapshots` | Sync cycle history | models_found, models_new, duration_ms |
| `episodic_memories` | Task execution records | workspace_id, task_type, outcome, quality_score |
| `skills` | Auto-extracted skills | workspace_id, slug, trigger_patterns, confidence |
| `knowledge_entries` | Domain knowledge | workspace_id, kind, content, confidence |
| `agent_evolutions` | Strategy changes | agent_name, evolution_type, after_state |
| `reflection_reports` | Self-analysis reports | workspace_id, tasks_analyzed, recommendations |

## Security Model

### Secrets Management

- All secrets stored in `.env` (gitignored)
- Never hardcoded in source code
- Docker secrets externalized via `${VAR:-default}` syntax
- Config validator blocks startup with default secrets in production

### Authentication

- JWT tokens with configurable expiry (default 24h)
- `CurrentUser` / `AdminUser` type-safe dependencies
- Optional auth middleware for public endpoints

### Rate Limiting

- Default: 60/minute per IP
- `/api/v1/run`: 10/minute
- `/api/v1/plan`: 20/minute
- `/api/v1/verify`: 30/minute
- Storage: Redis-backed via slowapi

### Container Isolation

- Docker sandbox for code execution
- Read-only Docker socket mount (`:ro`)
- No source mount in production images
- Filtered network access for sandboxes
