# System Design

## Architecture
The platform uses a modular monorepo with app runtimes (`api`, `web`, `worker`, `scheduler`), domain services, and shared packages.

## Service Communication
- Sync: REST between web and API
- Async: event payloads via Redis-backed queues (expandable to Kafka/NATS)
- Data plane: PostgreSQL + ChromaDB + Redis

## Scalability
- Horizontally scale stateless services
- Background workers consume queues
- Introduce per-tenant sharding and caching policies

## Event Flow
1. User message enters `/chat`.
2. Orchestrator routes to support/lead/scheduling agent.
3. Agent may call RAG retrieval and CRM tools.
4. Automation engine emits workflow events.
5. Notification service sends follow-up.

## Voice Architecture (Future)
Voice service exposes Twilio webhooks, Deepgram streaming transcription, and LiveKit media sessions with shared orchestration contracts.
