# Docker Compose

The [Compose file](docker-compose.yml) runs the Next.js standalone image, the FastAPI image, a PostgreSQL 16 image with pgvector available, and Redis. Compose waits for PostgreSQL and Redis health before starting the API and checks API liveness before starting the frontend. Only the PostgreSQL volume is durable by design.

```mermaid
flowchart LR
  Browser -->|"127.0.0.1:3000"| Web
  Browser -->|"127.0.0.1:8000"| API
  API -->|"postgres:5432"| Postgres
  API -->|"redis:6379 configuration"| Redis
  Postgres --> Volume["postgres_data"]
  Fixtures -->|"read only"| API
  Knowledge -->|"read only"| API
```

Run `docker compose config --quiet`, `docker compose up --build --wait`, and `python scripts/smoke.py` from the root. Use `docker compose logs api web` and `docker compose ps` to diagnose failed startup. The process health check does not guarantee provider availability. Check an actual research run to validate database and fixture access.

The browser API host and internal database hosts serve different network contexts. Build the frontend with the externally reachable API origin. Do not use development credentials on a shared host. Stop with `docker compose down` to retain data. Adding `--volumes` removes the database volume. [Operations](OPERATIONS.md)
