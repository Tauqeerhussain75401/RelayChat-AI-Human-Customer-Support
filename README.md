# RelayChat

AI + human customer support for Shopify stores over WhatsApp. Multi-tenant SaaS.

```
apps/
  portal/         Next.js web portal (dashboard, inbox, AI settings)
  shopify-app/    Shopify app (install, OAuth, billing) - generated in phase 1
  windows-bot/    PySide6 Windows app that runs the WhatsApp Web session
backend/
  relaychat/      FastAPI modular monolith (tenants, auth, devices, shopify,
                  conversations, automation, whatsapp)
  workers/        Celery workers
  migrations/     Alembic migrations
  tests/
infra/            Docker Compose for local development
docs/             Plan and architecture decisions
```

## Run locally

Needs Docker Desktop, Python 3.12+ and Node 22.

```bash
cp .env.example .env
docker compose -f infra/docker-compose.yml up --build
# API: http://localhost:8000/docs   Health: http://localhost:8000/health
```

Backend without Docker (PostgreSQL running locally):

```bash
cd backend
python -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn relaychat.main:app --reload
pytest -q          # needs a database named relaychat_test
```

Portal:

```bash
cd apps/portal && npm install && npm run dev   # http://localhost:3000
```

## What works now (phase 0)

- `POST /api/v1/auth/signup` creates a business (tenant), its five roles and the owner user.
- `POST /api/v1/auth/login` and `GET /api/v1/auth/me` with short-lived JWTs.
- PostgreSQL schema from the architecture doc with composite tenant keys, so the database
  refuses links between two businesses' records, and duplicate WhatsApp message ids.
- WhatsApp adapter contract shared by backend and bot, and the bot's pacing guards.

See [docs/plan.md](docs/plan.md) for the phases.
