<p align="center">
  <img src="https://img.shields.io/badge/AgentOS-v8.0.0-4c6ef5?style=for-the-badge&logo=python&logoColor=white" alt="Version">
  <img src="https://img.shields.io/github/actions/workflow/status/HiTechTN/agentos/ci.yml?style=for-the-badge&logo=githubactions&logoColor=white&label=Build" alt="Build">
  <img src="https://img.shields.io/github/license/HiTechTN/agentos?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="License">
  <img src="https://img.shields.io/badge/docker%20compose-up-blue?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Desktop-Tauri_v2-FFC131?style=for-the-badge&logo=tauri&logoColor=white" alt="Tauri">
  <img src="https://img.shields.io/badge/Mobile-React%20Native-61DAFB?style=for-the-badge&logo=react&logoColor=white" alt="React Native">
  <img src="https://img.shields.io/badge/100%25_coverage-success?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests">
  <img src="https://img.shields.io/badge/Smart%20Router-28_models-4c6ef5?style=for-the-badge&logo=openai&logoColor=white" alt="Smart Router">
  <img src="https://img.shields.io/badge/Intelligence%20Engine-Self--Improving-7950f2?style=for-the-badge&logo=deepnote&logoColor=white" alt="Intelligence Engine">
  <img src="https://img.shields.io/badge/Observability-Jaeger-29BEB0?style=for-the-badge&logo=grafana&logoColor=white" alt="Jaeger">
  <img src="https://img.shields.io/badge/Storage-S3_Friendly-569A31?style=for-the-badge&logo=minio&logoColor=white" alt="MinIO">
  <img src="https://img.shields.io/badge/Sub--Agents-4-brightgreen?style=for-the-badge" alt="Sub-Agents">
  <img src="https://img.shields.io/badge/MCP-Ready-ff6b6b?style=for-the-badge&logo=openai&logoColor=white" alt="MCP">
</p>

<h1 align="center">🤖 AgentOS</h1>
<p align="center"><b>AI Agent Orchestration System</b> · Transformez une intention en workflow IA exécutable</p>

<p align="center">
  <a href="#-quick-install">🚀 Quick Install</a> •
  <a href="#-architecture">🏗️ Architecture</a> •
  <a href="#-agents--sub-agents">🎯 Agents</a> •
  <a href="#-features">✨ Features</a> •
  <a href="#-quick-start">📖 Quick Start</a> •
  <a href="#-api">📡 API</a>
</p>

<br>

---

## 🚀 Quick Install

```bash
curl -sSL https://raw.githubusercontent.com/HiTechTN/agentos/main/install.sh | bash
```

<details>
<summary><b>⚙️ What this does</b> — click to expand</summary>

| Step | Action |
|------|--------|
| 1 | Interactive menu with 6 install options |
| 2 | Detects available ports (auto-resolves conflicts) |
| 3 | Clones the repo, copies `.env.example` → `.env` |
| 4 | Pulls Docker images, runs `docker compose up -d` |
| 5 | Preserves `.env` port overrides on subsequent runs |

> **Prerequisites**: git · docker · docker compose · bash 4+
</details>

---

## 🏗️ Architecture

```mermaid
flowchart TB
    User([User Prompt]) --> Plan[Planner Sub-Agent / Plan Mode]
    Plan --> Orch[Orchestrator / LangGraph State Machine]

    subgraph SubAgents["Sub-Agent System"]
        Planner[Planner / Architecture]
        Verifier[Verifier / Validation]
        Explorer[Explorer / Code Search]
        Reviewer[CodeReviewer / Security Review]
    end

    subgraph Agents["Domain Agents"]
        Dev[DevAgent / Code, CI/CD, Deploy]
        Content[ContentAgent / SEO, Images, CMS]
        Marketing[MarketingAgent / Email, Ads, Analytics]
        Commerce[CommerceAgent / Catalog, Checkout, FAQ]
    end

    Orch --> SubAgents
    Orch --> Agents

    subgraph Memory["Memory Layer"]
        PG[(PostgreSQL + pgvector)]
        RC[(Redis Cache)]
    end

    Agents --> Memory
    Agents --> HITL{HITL / Human Approval}
    HITL -->|Approved| Output[Deploy / Publish / Charge]
    HITL -->|Rejected| Log[Audit Log]
    Output --> Log
    SubAgents --> Kanban[Kanban Board / 6 Columns]
    SubAgents --> Pulse[Pulse Dashboard / Real-time Metrics]
```

### 🔄 Pipeline Flow (Plan → Code → Verify)

```
User Prompt
  ↓
@Planner → Structured Plan (phases, tasks, dependencies, risks)
  ↓
Main Agent dispatches to domain agents + sub-agents
  ↓
@Verifier validates output → @CodeReviewer audits → Kanban updates
  ↓
Git worktree isolation → parallel execution without conflicts
  ↓
Pulse dashboards + Slack/Console notifications
  ↓
HITL gate → Deploy / Publish / Charge
```

<details>
<summary><b>📦 Services</b></summary>

| Container | Role | Port |
|-----------|------|------|
| `postgres` | PostgreSQL 17 + pgvector | 5432 |
| `redis` | Redis 7 + AOF persistence | 6379 |
| `ollama` | Local LLM fallback (qwen2.5) | 11434 |
| `mailhog` | SMTP email preview | 1025 · 8025 |
| `strapi` | Headless CMS | 1337 |
| `jaeger` | Distributed tracing (OTLP) | 16686 · 4318 |
| `minio` | S3-compatible object storage | 9000 · 9001 |
| `caddy` | TLS reverse proxy | 80 · 443 |
| `app` | FastAPI orchestrator | 8000 |
| `web` | Next.js dashboard | 3000 |

> 🔌 Ports auto-detected on fresh install — `install.sh` finds free ports if defaults are taken. `.env` port overrides preserved on updates.

</details>

---

## 🎯 Agents & Sub-Agents

### Domain Agents

<table>
<tr>
  <td width="25%" align="center">
    <h3>💻 DevAgent</h3>
    <span style="background:#e7f5ff;color:#1971c2;padding:2px 8px;border-radius:4px;font-size:12px">code</span>
    <p>Scaffold repos · CI/CD · Tests · Deploy</p>
    <small>🔧 GitHub API · Docker · pytest</small>
  </td>
  <td width="25%" align="center">
    <h3>📝 ContentAgent</h3>
    <span style="background:#f3f0ff;color:#7048e8;padding:2px 8px;border-radius:4px;font-size:12px">content</span>
    <p>SEO copy · Images · CMS · Calendar</p>
    <small>✍️ GPT-4o · Replicate · Strapi</small>
  </td>
  <td width="25%" align="center">
    <h3>📊 MarketingAgent</h3>
    <span style="background:#fff0f6;color:#c2255c;padding:2px 8px;border-radius:4px;font-size:12px">growth</span>
    <p>Segments · Campaigns · Ads · Reports</p>
    <small>📧 SMTP · Meta/Google · GA4</small>
  </td>
  <td width="25%" align="center">
    <h3>💰 CommerceAgent</h3>
    <span style="background:#ebfbee;color:#2b8a3e;padding:2px 8px;border-radius:4px;font-size:12px">sales</span>
    <p>Catalog · Pricing · Stripe · FAQ</p>
    <small>💳 Stripe · Redis · LangChain</small>
  </td>
</tr>
</table>

### Sub-Agent System

| Sub-Agent | Role | Auto-Route Trigger |
|-----------|------|-------------------|
| **@Planner** | Architecture design, structured plan with phases/tasks/risks | `plan`, `design`, `architecture`, `how to` |
| **@Verifier** | Code validation, lint, type safety, coverage | `verify`, `validate`, `test`, `check quality` |
| **@Explorer** | Codebase navigation, dependency tracing | `explore`, `find`, `search`, `where is` |
| **@CodeReviewer** | Security audit, performance, architecture review | `review`, `audit`, `security check` |

Sub-agents auto-route based on task intent, or invoke explicitly via `POST /api/v1/sub-agent/run`.

Custom sub-agents: create markdown files in `~/.agentos/subagents/<name>.md` with YAML frontmatter.

---

## ✨ Features

| | Feature | Description |
|---|---------|-------------|
| 🖥️ | **Cross-Platform UI** | Next.js 16 · Tauri v2 Desktop · React Native Mobile (Expo) |
| 🤖 | **4 Domain Agents** | Dev, Content, Marketing, Commerce — each with domain-specific tools |
| 🧩 | **Sub-Agent System** | @Planner, @Verifier, @Explorer, @CodeReviewer with auto-routing + custom |
| 📋 | **Plan Mode** | Structured plans with phases, tasks, risks, dependencies, architecture |
| ✅ | **Verify Mode** | Automatic code validation with JSON issue tracking |
| 👤 | **User Auth System** | Register, login, OAuth (Google/GitHub), JWT tokens, admin auto-promotion |
| 🛡️ | **Admin Panel** | Manage settings, services, LLM models, users — 7 admin API endpoints |
| 📊 | **Kanban Board** | 6 columns (backlog → done), full CRUD, WebSocket updates |
| 📈 | **Pulse Dashboards** | Real-time metrics, agent activity, task tracking |
| 🔗 | **MCP Integration** | Register and call any MCP-compatible tool server |
| 📝 | **AGENTS.md Rules** | Project rules, global rules, plan rules with auto-init |
| 🔄 | **LLM Fallback** | OpenRouter → Ollama local → degraded response |
| 🧩 | **Vector Memory** | PostgreSQL + pgvector (768d) for project context |
| ⚡ | **Redis Cache** | Tiered TTL: LLM · sessions · projects |
| ⛔ | **Circuit Breaker** | Auto-disables agents after 3 consecutive failures |
| 📋 | **JSON Logging** | Immutable structured logs with secret masking |
| 🏖️ | **Docker Sandbox** | Isolated execution, filtered network, resource limits |
| 🎯 | **Configurable Priority** | Task priority system (0–10) |
| 📦 | **1-Click Deploy** | `docker compose up` — full stack in one command |
| ⚡ | **Parallel Execution** | Independent agents run concurrently via asyncio.gather |
| 🔄 | **Multi-Model Routing** | Claude for code, GPT-4o for content, Mixtral for analysis |
| 🧠 | **Smart LLM Router** | Routes to best free OpenRouter model per task type, auto-rotates on rate limits |
| 🔍 | **Model Auto-Discovery** | Discovers and benchmarks new free models daily, zero manual config |
| 💾 | **LLM Response Cache** | In-memory SHA256-keyed cache reduces API costs |
| 📡 | **WebSocket Logs** | Real-time log streaming at `/ws/logs` |
| 📊 | **Prometheus Metrics** | `/metrics` endpoint for counters, histograms, gauges |
| 🔍 | **Distributed Tracing** | OpenTelemetry spans exported to Jaeger |
| 🔔 | **Notifications** | Slack + Console multi-channel broadcasts |
| 🗓️ | **Scheduler** | Cron-based periodic task execution + nightly self-reflection at 2am |
| 🧠 | **Intelligence Engine** | Episodic memory, skills registry, knowledge base, self-reflection, context enrichment for continuous self-improvement |
| 🏢 | **Workspaces** | Multi-tenant project isolation |
| 🌲 | **Git Worktree** | Safe parallel execution in isolated branches |

<details>
<summary><b>🔒 Security & Compliance</b></summary>

- Secrets in `.env` only — never in code
- Partial secret masking in logs (tokens masked)
- Sandbox with filtered network access
- JWT/session-based auth for dashboard
- Audit trail via immutable JSON logs
- HITL gate on all destructive actions (deploy, publish, charge)
</details>

---

## 📖 Quick Start

### 1️⃣ Configure

```bash
cp .env.example .env
# Edit .env with your API keys (or use defaults for local-only mode)
```

### 2️⃣ Launch

```bash
docker compose up -d
```

<details>
<summary><b>⏳ Wait for health checks</b></summary>

```bash
watch docker compose ps  # Wait until all services are "healthy"
```
</details>

### 3️⃣ Verify

```bash
curl http://localhost:8000/health
# → {"status":"ok","version":"8.0.0","environment":"development"}
```

### 4️⃣ Run a workflow

```bash
curl -X POST http://localhost:8000/api/v1/run \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Create a landing page for a SaaS product"}'
```

### 5️⃣ Create a plan (Plan Mode)

```bash
curl -X POST http://localhost:8000/api/v1/plan \
  -H "Content-Type: application/json" \
  -d '{"goal": "Build an e-commerce site with Stripe payments"}'
```

### 6️⃣ Check the Kanban board

```bash
curl http://localhost:8000/api/v1/kanban/default
```

### 7️⃣ View Pulse dashboard

```bash
curl http://localhost:8000/api/v1/pulse/default
```

---

## 🎮 Makefile Commands

<table>
<tr><th>Command</th><th>Description</th></tr>
<tr><td><code>make up</code></td><td>Start all services</td></tr>
<tr><td><code>make down</code></td><td>Stop all services</td></tr>
<tr><td><code>make logs</code></td><td>Follow logs</td></tr>
<tr><td><code>make test</code></td><td>Run pytest with coverage</td></tr>
<tr><td><code>make lint</code></td><td>Run ruff + mypy</td></tr>
<tr><td><code>make shell</code></td><td>Open app container shell</td></tr>
<tr><td><code>make seed</code></td><td>Seed database</td></tr>
<tr><td><code>make clean</code></td><td>Clean volumes</td></tr>
<tr><td><code>make reset</code></td><td>Full reset (down → clean → up)</td></tr>
<tr><td><code>make backup</code></td><td>Backup PostgreSQL</td></tr>
</table>

---

## 📡 API

### Core

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/health/full` | GET | Full health (DB, Redis, Ollama) |
| `/metrics` | GET | Prometheus metrics |
| `/guide` | GET | Interactive guide page |
| `/docs` | GET | Swagger UI |
| `/ws/logs` | WS | Real-time log stream |

### Auth

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/auth/register` | POST | Register a new user |
| `/api/v1/auth/login` | POST | Login with email/password |
| `/api/v1/auth/oauth` | POST | Social OAuth login (Google/GitHub) |
| `/api/v1/auth/me` | GET | Get current user profile |

### Admin

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/admin/settings` | GET | Get app settings |
| `/api/v1/admin/settings` | PUT | Update app settings |
| `/api/v1/admin/services` | GET | Get service statuses |
| `/api/v1/admin/services` | POST | Restart a service |
| `/api/v1/admin/llm/models` | GET | List available LLM models |
| `/api/v1/admin/llm/select` | POST | Select active LLM model |
| `/api/v1/admin/users` | GET | List users (admin only) |

### Smart LLM Router

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/llm/router/status` | GET | Router health & rate-limit status |
| `/api/v1/llm/router/models` | GET | Categorized model listing |

### Model Discovery & Rotation

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/llm/models/catalog` | GET | Full model catalog with stats |
| `/api/v1/llm/models/sync` | POST | Manual model discovery sync (admin) |
| `/api/v1/llm/models/health` | GET | Health check per WorkType |
| `/api/v1/llm/models/{id}/disable` | POST | Disable a model (admin) |
| `/api/v1/llm/models/rotation/status` | GET | Recent rotation log entries |

### Workflow

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/run` | POST | Execute a workflow |
| `/api/v1/status/{session_id}` | GET | Get workflow status |
| `/api/v1/trace/{session_id}` | GET | Trace spans for a workflow |

### Plan → Code → Verify

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/plan` | POST | Create structured plan from goal |
| `/api/v1/verify` | POST | Verify code changes |
| `/api/v1/sub-agent/run` | POST | Execute any sub-agent |
| `/api/v1/sub-agents` | GET | List available sub-agents |

### Kanban Board

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/kanban/{project_id}/cards` | POST | Add a card |
| `/api/v1/kanban/{project_id}` | GET | Get board columns |
| `/api/v1/kanban/{project_id}/move` | PUT | Move card between columns |
| `/api/v1/kanban/{project_id}/cards/{card_id}` | DELETE | Delete card |

### Pulse Dashboard

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/pulse/{project_id}` | GET | Dashboard snapshot |
| `/api/v1/pulse/{project_id}/timeline` | GET | Metrics timeline |

### HITL

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/hitl/approve` | POST | Approve a pending action |
| `/api/v1/hitl/reject` | POST | Reject a pending action |
| `/api/v1/hitl/pending` | GET | List pending approvals |

### Scheduler & Workspaces

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/scheduler/create` | POST | Create a scheduled task |
| `/api/v1/scheduler/tasks` | GET | List scheduled tasks |
| `/api/v1/workspaces` | GET | List workspaces |
| `/api/v1/workspaces` | POST | Create workspace |

### MCP Integration

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/mcp/register` | POST | Register an MCP server |
| `/api/v1/mcp/servers` | GET | List registered MCP servers |
| `/api/v1/mcp/{server}/call/{tool}` | POST | Call an MCP tool |

### Rules Management

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/rules` | GET | Get all rules |
| `/api/v1/rules/init` | POST | Initialize AGENTS.md |

### Git Worktree

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/worktree` | POST | Create worktree |
| `/api/v1/worktree` | GET | List worktrees |
| `/api/v1/worktree/rebase` | POST | Rebase to main |
| `/api/v1/worktree/{branch}` | DELETE | Remove worktree |

### Intelligence Engine

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/intelligence/memories/{id}` | GET | List episodic memories |
| `/api/v1/intelligence/memories/{id}/stats` | GET | Memory performance stats |
| `/api/v1/intelligence/skills/{id}` | GET | List skills |
| `/api/v1/intelligence/knowledge/{id}` | GET | List knowledge |
| `/api/v1/intelligence/knowledge/{id}` | POST | Add knowledge entry |
| `/api/v1/intelligence/reflect/{id}` | POST | Trigger self-reflection |
| `/api/v1/intelligence/reflect/{id}/reports` | GET | List reflection reports |
| `/api/v1/intelligence/evolutions/{id}` | GET | List agent evolutions |

### Project & LLM

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/project/export` | POST | Export project data |
| `/api/v1/project/import` | POST | Import project data |
| `/api/v1/llm/cache/clear` | POST | Clear LLM response cache |
| `/api/v1/notify/test` | POST | Test notification channel |
| `/docs` | GET | Swagger UI |

<details>
<summary><b>📝 Example: Plan → Code → Verify</b></summary>

```bash
# 1. Create a plan
PLAN=$(curl -s -X POST http://localhost:8000/api/v1/plan \
  -H "Content-Type: application/json" \
  -d '{"goal": "Add user authentication"}' | python3 -m json.tool)

# 2. Run workflow from plan
WORKFLOW=$(curl -s -X POST http://localhost:8000/api/v1/run \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Add user authentication"}')
SESSION_ID=$(echo $WORKFLOW | grep -o '"session_id":"[^"]*"' | cut -d'"' -f4)

# 3. Verify the output
curl -X POST http://localhost:8000/api/v1/verify \
  -H "Content-Type: application/json" \
  -d '{"task": "Add user authentication", "code_changes": []}'

# 4. Check Kanban
curl -s http://localhost:8000/api/v1/kanban/default | python3 -m json.tool

# 5. View Pulse
curl -s http://localhost:8000/api/v1/pulse/default | python3 -m json.tool
```
</details>

---

## 🌐 Dashboard

Open **[http://localhost:3000](http://localhost:3000)** in your browser.

```
┌──────────────────────────────────────────────────────────┐
│  AgentOS v8.0.0 Dashboard  [Chat] [Admin] [Deploy] [Guide]│
├──────────────────┬───────────────────────────────────────┤
│  💬 Chat LLM     │  📊 Pulse Dashboard                   │
│  ┌──────────────┐│  Latency ●  Agent Activity ●  Tasks   │
│  │ Type a msg…  ││  ╱‾‾‾╲ ╱╲                            │
│  └──────────────┘│  ╲___╱ ╲╱ ╱‾╲                         │
│  [▶ Send]        │      Agent Activity Chart             │
├──────────────────┼───────────────────────────────────────┤
│  📋 Kanban Board │  🚀 Deploy Assistant                  │
│  ToDo│InProg│Done│  1. Server   2. Keys   3. Deploy      │
├──────────────────┴───────────────────────────────────────┤
│  ⚡ 716 tests · 100% coverage · ruff ✓ · mypy ✓ · bandit ✓  │
└──────────────────────────────────────────────────────────┘
```

### Available Platforms

| Platform | Tech | Status |
|----------|------|--------|
| 🌐 **Web** | Next.js 16 + Tailwind v4 | ✅ `npm run build` |
| 🖥️ **Desktop** | Tauri v2 (Rust) | ✅ `.deb` · `.rpm` · `.AppImage` |
| 📱 **Mobile** | React Native (Expo) | ✅ APK built · iOS needs Apple Developer Program |

**Login**: Register at `/api/v1/auth/register` or use `admin@agentos.local` (auto‑promoted if in `ADMIN_EMAILS`)

---

## 🗂️ Project Structure

<details>
<summary><b>Click to expand</b></summary>

```
agentos/
├── docker-compose.yml     # 10 services: postgres, redis, ollama, mailhog, strapi, jaeger, minio, caddy, app, web
├── Dockerfile             # Python 3.13 app container
├── Makefile               # 12 automation commands
├── .env.example           # 99 env vars with demo defaults
├── install.sh             # Interactive 6-option installer
├── build/build.sh         # Multi-platform package builder (wheel → tar.gz → .deb → .rpm)
├── docs/                  # GitHub Pages landing page
├── ui/                    # Cross-platform app (Next.js 16 + Tauri v2 Desktop)
│   ├── src/               # 10 pages: Dashboard, Chat, Agents, Sessions, Kanban, Pulse, Settings, Deploy, Guide
│   ├── src-tauri/         # Tauri v2 Rust backend (Linux .deb/.rpm/.AppImage)
│   └── setup.sh           # One-command environment setup
├── mobile/                # React Native (Expo) app
│   ├── app/               # 6 screens via Expo Router
│   ├── components/        # Reusable UI components
│   ├── services/          # API client, auth, offline queue
│   └── app.json           # Expo config
├── AGENTS.md              # Project rules (auto-init)
└── app/
    ├── main.py            # FastAPI entrypoint with 40+ routes
    ├── routes/
    │   ├── auth.py        # Register, login, OAuth, profile
    │   └── admin.py       # Settings, services, LLM, users
    ├── orchestrator.py    # LangGraph state machine (retry×3, circuit breaker, parallel)
    ├── scheduler.py       # Cron-based periodic task executor
    ├── kanban.py          # Kanban board with WebSocket updates
    ├── pulse.py           # Real-time dashboard metrics
    ├── git_worktree.py    # Git worktree isolation for parallel agents
    ├── agents/
    │   ├── base.py        # Abstract agent with HITL, LLM fallback
    │   ├── sub_agent.py   # Sub-agent system (@Planner, @Verifier, @Explorer, @CodeReviewer)
    │   ├── rules.py       # AGENTS.md rule system
    │   ├── dev.py         # scaffold, test, lint, deploy
    │   ├── content.py     # write, image, calendar, publish
    │   ├── marketing.py   # segment, email, ads, report
    │   └── commerce.py    # catalog, pricing, checkout, inventory, faq
    ├── workflow/
    │   ├── planner.py     # Plan Mode — structured plan output
    │   └── verifier.py    # Verify Mode — automatic validation
    ├── mcp/
    │   └── server.py      # MCP Model Context Protocol integration
    ├── memory/
    │   ├── vector_store.py # pgvector 768d + JSON fallback
    │   ├── cache.py        # Redis + local dict fallback
    │   ├── session.py      # Session persistence + fallback
    │   └── workspace.py    # Multi-tenant workspace manager
    ├── config/
    │   ├── settings.py     # Pydantic Settings
    │   ├── policies.yaml   # Security + orchestration policies
    │   └── prompts.yaml    # System prompts per agent
    ├── utils/
    │   ├── logging.py      # JSON immutable logs + secret masking + WebSocket broadcast
    │   ├── api_clients.py  # OpenRouter + Ollama + degraded + cache
    │   ├── hitl_gateway.py # Webhook + CLI approval
    │   ├── sandbox.py      # Docker container isolation
    │   ├── metrics.py      # Prometheus counters, histograms, gauges
    │   ├── telemetry.py    # OpenTelemetry tracing with Jaeger export
    │   ├── notifications.py # Slack + Console multi-channel
    │   └── llm_router.py   # SmartLLMRouter — 28 models, 8 WorkTypes, 4-level fallback
    ├── tests/
    │   ├── conftest.py            # Fixtures, mocks (Redis, LLM, settings)
    │   ├── test_auth.py           # JWT auth, token creation/validation
    │   ├── test_auth_routes.py    # Auth endpoint integration tests
    │   ├── test_admin_routes.py   # Admin endpoint tests
    │   ├── test_orchestrator.py   # 10+ tests
    │   ├── test_hitl.py           # 7 tests
    │   ├── test_memory.py         # 9 tests
    │   ├── test_memory_cache.py   # Cache read/write/fallback tests
    │   ├── test_advanced.py       # 15+ tests (v2/v3 features)
    │   ├── test_v3_features.py    # 15+ tests (v3 features)
    │   ├── test_v4_features.py    # 25+ tests (sub-agents, kanban, pulse, mcp, rules)
    │   ├── test_llm_router.py     # 49 tests (SmartLLMRouter)
    │   ├── test_llm_cache.py      # LLM response cache lifecycle
    │   ├── test_rate_limit.py     # Rate limit configuration
    │   ├── test_request_id.py     # Request ID middleware
    │   ├── test_responses.py      # APIResponse envelope tests
    │   ├── test_debugger_agent.py # @Debugger sub-agent tests
    │   ├── test_main_routes.py    # Route coverage tests
    │   └── test_small_gaps.py     # Edge-case coverage tests
    └── web/                # Legacy dashboard (deprecated, see ui/)
        ├── app/            # Pages, layouts, components
        └── Dockerfile.web  # Standalone container
```
</details>

---

## 🧪 Testing

```bash
# Full test suite with 100% coverage gate
uv run pytest app/tests/ --cov=app --cov-fail-under=100 -v

# Lint + type check + security
uv run ruff check app/ && uv run mypy app/ --strict && uv run bandit -r app/ -ll
```

| Metric | Target | Current |
|--------|--------|---------|
| Coverage | 100% | **100%** ✅ |
| Tests | 1000+ | **1050+** ✅ |
| ruff | 0 errors | **0** ✅ |
| mypy strict | 0 errors | **0** ✅ |
| bandit HIGH/MEDIUM | 0 issues | **0** ✅ |
| Docker Compose | Valid | **✅** |
| Alembic | Up-to-date | **✅** |

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit (`git commit -m 'Add amazing feature'`)
4. Push (`git push origin feature/amazing`)
5. Open a Pull Request

---

## 📊 Status

| Service | Status |
|---------|--------|
| CI/CD | [![Build](https://github.com/HiTechTN/agentos/actions/workflows/ci.yml/badge.svg)](https://github.com/HiTechTN/agentos/actions/workflows/ci.yml) |
| Docker App | `ghcr.io/hitechtn/agentos:latest` |
| Docker Web | `ghcr.io/hitechtn/agentos/web:latest` |
| Landing | [hitechtn.github.io/agentos](https://hitechtn.github.io/agentos/) |
| License | [MIT](LICENSE) |
| Latest Release | [v8.0.0](https://github.com/HiTechTN/agentos/releases/tag/v8.0.0) |

---

<p align="center">
  <b>Built with</b>
  <br>
  <img src="https://img.shields.io/badge/Python_3.13-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/LangGraph-FF6F00?logo=langchain&logoColor=white" alt="LangGraph">
  <img src="https://img.shields.io/badge/PostgreSQL_17-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Redis-FF4438?logo=redis&logoColor=white" alt="Redis">
  <img src="https://img.shields.io/badge/OpenRouter-FF6B6B?logo=openai&logoColor=white" alt="OpenRouter">
  <img src="https://img.shields.io/badge/Next.js_16-000000?logo=next.js&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/Tauri_v2-FFC131?logo=tauri&logoColor=white" alt="Tauri">
  <img src="https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white" alt="Docker">
  <br><br>
  <a href="https://github.com/HiTechTN/agentos">📦 GitHub</a> ·
  <a href="https://hitechtn.github.io/agentos/">🌐 Landing Page</a> ·
  <a href="https://hitechtn.github.io/agentos/guide.html">📖 Guide</a> ·
  <a href="https://github.com/HiTechTN/agentos/releases">📝 Releases</a>
</p>
