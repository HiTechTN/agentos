# Deployment Guide — AgentOS v8.0.0

## Prerequisites

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| Docker | 24.0+ | 27.0+ |
| Docker Compose | v2.20+ | v2.29+ |
| RAM | 4 GB | 8 GB+ |
| CPU | 2 cores | 4 cores+ |
| Disk | 10 GB | 20 GB+ |
| GPU (optional) | — | NVIDIA 12GB+ VRAM for Ollama local |

## Quick Install (1 command)

```bash
curl -sSL https://raw.githubusercontent.com/HiTechTN/agentos/main/install.sh | bash
```

This script:
1. Shows an interactive menu with 6 install options
2. Auto-detects free ports if defaults are taken
3. Clones the repo, copies `.env.example` → `.env`
4. Pulls Docker images and runs `docker compose up -d`
5. Preserves `.env` port overrides on subsequent runs

## Manual Installation

```bash
# 1. Clone
git clone https://github.com/HiTechTN/agentos.git
cd agentos

# 2. Configure
cp .env.example .env
# Edit .env with your API keys (see Environment Variables below)

# 3. Launch
docker compose up -d

# 4. Wait for health checks
watch docker compose ps
# All services should show "healthy"

# 5. Verify
curl http://localhost:8000/health
```

## Critical Environment Variables

Generate strong secrets before deploying to production:

```bash
# Generate a JWT secret
openssl rand -hex 32
# → Copy output to JWT_SECRET in .env

# Generate a Strapi secret
openssl rand -hex 32
# → Copy output to STRAPI_JWT_SECRET in .env
```

| Variable | Default (INSECURE) | Required | Description |
|----------|-------------------|----------|-------------|
| `JWT_SECRET` | `agentos-jwt-secret-change-in-prod` | **YES** | JWT signing key — MUST change in prod |
| `OPENROUTER_API_KEY` | `sk-demo-openrouter-key-replace-me` | **YES** | OpenRouter API key for LLM calls |
| `POSTGRES_PASSWORD` | `agentos_demo_password` | **YES** | PostgreSQL password |
| `REDIS_PASSWORD` | `agentos_redis_demo` | **YES** | Redis password |
| `STRAPI_JWT_SECRET` | — | Optional | Strapi CMS JWT secret (if CMS enabled) |
| `STRAPI_ADMIN_JWT_SECRET` | — | Optional | Strapi admin JWT secret |
| `OPENAI_API_KEY` | — | Optional | For embeddings |
| `ANTHROPIC_API_KEY` | — | Optional | For direct Anthropic calls |
| `SLACK_WEBHOOK_URL` | — | Optional | Slack notifications |

## Production Deployment

### Build from CI (Recommended)

The CI/CD pipeline (`.github/workflows/ci.yml`) automatically:
1. Lints and type-checks the code
2. Runs security scans (bandit + gitleaks)
3. Runs full test suite with 100% coverage gate
4. Builds and pushes Docker image to `ghcr.io/hitechtn/agentos:latest`

### Pull and Deploy

```bash
# On your production server
cd /opt/agentos
git pull origin main

# Pull the latest image
docker compose pull

# Deploy (zero-downtime with rolling update)
docker compose up -d --remove-orphans

# Clean old images
docker system prune -f
```

### Important: No Source Mount in Production

The `docker-compose.yml` does **NOT** mount source code into the container.
The app runs from the pre-built Docker image. The only host mount is:

```yaml
volumes:
  - /var/run/docker.sock:/var/run/docker.sock:ro  # For sandbox isolation only
```

For development, use `docker-compose.override.yml` (gitignored) to add source mounts.

## TLS via Caddy

Caddy is configured as a reverse proxy on ports 80/443.
To enable TLS, update `docker/caddy/Caddyfile`:

```
your-domain.com {
    reverse_proxy app:8000
}
```

Caddy auto-provisions Let's Encrypt certificates.

## Rollback Procedure

```bash
# List available tags
git tag -l

# Checkout previous version
git checkout v8.0.0  # or any previous tag
docker compose pull
docker compose up -d

# Return to latest
git checkout main
docker compose pull
docker compose up -d
```

## Backup & Restore

```bash
# Backup PostgreSQL
docker compose exec postgres pg_dump -U agentos agentos > backup_$(date +%Y%m%d).sql

# Restore PostgreSQL
cat backup_20260718.sql | docker compose exec -T postgres psql -U agentos agentos
```

## Health Monitoring

```bash
# Check all services
docker compose ps

# Check app health endpoint
curl http://localhost:8000/health

# View Jaeger traces
open http://localhost:16686

# View Prometheus metrics
curl http://localhost:8000/metrics
```

## Pre-Production Security Checklist

- [ ] `JWT_SECRET` changed from default
- [ ] `POSTGRES_PASSWORD` changed from default
- [ ] `REDIS_PASSWORD` changed from default
- [ ] `OPENROUTER_API_KEY` configured
- [ ] TLS enabled via Caddy
- [ ] Rate limiting active (default: 60/minute)
- [ ] Non-essential ports not exposed publicly
- [ ] Docker socket mount is read-only (`:ro`)
- [ ] `.env` file permissions: `chmod 600 .env`
