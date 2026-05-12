# Enterprise AI Automation Platform

Enterprise-grade monorepo for AI-driven customer support, lead qualification, scheduling, CRM orchestration, and workflow automation.

## Core Capabilities
- AI customer support chatbot with memory and handoff
- Lead qualification and CRM sync
- Appointment scheduling with calendar abstractions
- RAG knowledge base ingestion and retrieval
- Multi-agent orchestration and tool routing
- Event-driven automation and notifications
- Voice integration-ready architecture (Twilio/Deepgram/LiveKit placeholders)

## Architecture Overview
```mermaid
flowchart LR
  Web[Next.js Dashboard] --> API[FastAPI API Gateway]
  API --> Agents[AI Agents Service]
  API --> RAG[RAG Service]
  API --> CRM[CRM Service]
  API --> Auto[Automation Service]
  API --> Notify[Notification Service]
  API --> Int[Integration Service]
  API --> PG[(PostgreSQL)]
  API --> Redis[(Redis)]
  RAG --> Chroma[(ChromaDB)]
  Worker[Async Worker] --> Auto
  Scheduler[Scheduler] --> Auto
```

## Monorepo Structure
See `docs/architecture/system-design.md` for full details.

## Local Setup
1. Copy env file: `cp .env.example .env`
2. Start stack: `docker compose up --build`
3. API: http://localhost:8000/docs
4. Web: http://localhost:3000

## Tooling
- Backend: Python 3.12, FastAPI, SQLAlchemy, Alembic
- Frontend: Next.js 15, TypeScript, Tailwind, shadcn-style components
- Infra: Docker, Nginx, GitHub Actions
- Quality: ruff, black, mypy, eslint, prettier, pre-commit

## Environment Variables
See `.env.example` and `docs/deployment/environment.md`.

## Roadmap
- Full OAuth SSO and tenant-scoped RBAC
- Production event bus (NATS/Kafka)
- Real voice orchestration and live call controls
- Advanced analytics and forecasting

## Screenshots
- `docs/diagrams/dashboard-placeholder.png` (placeholder)
