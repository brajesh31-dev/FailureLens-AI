# Backend runtime and service boundaries

## Startup and dependencies

[FastAPI lifespan](../api/app/main.py) initializes the configured database, seeds saved identities and registers the graph executor. Request-scoped SQLAlchemy sessions come from [db.py](../api/app/db.py). [get_settings](../api/app/config.py) caches parsed settings per process. Restart after changing runtime variables.

[Company search](../api/app/routes/companies.py) can populate resolved SEC identities using [repository helpers](../api/app/services/repository.py). A research POST must refer to an existing company, either its database ID or an applicable CIK fallback. The API returns a run reference while an API background task performs research.

```mermaid
sequenceDiagram
  Client->>API: Search public company
  API->>Database: Resolve or upsert identity
  Client->>API: Submit research request
  API->>Database: Create queued run
  API-->>Client: HTTP 202 and run ID
  API->>Executor: Start background task
  Executor->>Database: Store per-stage and final state
  Client->>API: Get report and evidence
  API-->>Client: Run-scoped artifacts
```

## Background task lifecycle

Replay uses [load_replay_case](../api/app/services/replay.py). Live invokes registered [run_research](../api/app/graph/runner.py) with a separate session and stage wrappers. Progress is recorded in the stored run. Results are persisted when the graph terminates. If stage errors cause partial completion, inspect the response state, error code, node statuses and available report fields. An API process restart can abandon an active task. Check the previous terminal state before submitting a new task to avoid duplicate provider use.

The database WebSocket route publishes changed snapshots with a short periodic wait. Poll status when persistent connection support is unavailable. SSE text delivery belongs to the assistant route and is independent of research progress. Both transports need proxy support in hosted deployments.

## Validation and troubleshooting

The API passes through FastAPI and Pydantic validation, with explicit not-found, audio bounds and provider error paths. The schema exposes response models under `/openapi.json`. Use the [API reference](../API.md) for request parameters and status conventions.

Check `/healthz` for liveness and `/api/health` for mode, then run [scripts/smoke.py](../scripts/smoke.py). If liveness passes while research fails, inspect session connectivity, fixture mounts, or provider error state. Isolate tests with SQLite and mocked provider responses. [Data model](../DATA_MODEL.md) · [Operations](../OPERATIONS.md)
