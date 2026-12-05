# Implementation inventory

| Area | Evidence | Implemented | Boundary |
| --- | --- | --- | --- |
| Bootstrap | [main.py](../api/app/main.py) | Table initialization, demo seeding, routes, research executor registration | Startup table creation does not migrate existing schemas |
| Company lookup | [companies.py](../api/app/routes/companies.py), [sec.py](../api/app/providers/sec.py) | Saved cases and SEC catalog | U.S. public company coverage |
| Research | [research.py](../api/app/routes/research.py), [runner.py](../api/app/graph/runner.py) | API task submission, status, persisted results, database-backed WebSocket | No durable job queue or Redis pub/sub |
| Graph | [workflow.py](../api/app/graph/workflow.py) | Live handlers, parallel branches, bounded revision | Provider-dependent output and coverage |
| Analysis | [analysis](../api/app/analysis) | Ratios, inflection candidates, outcome classification and citation/numeric guards | No causal certification or complete semantic checking |
| Persistence | [models.py](../api/app/models.py), [repository.py](../api/app/services/repository.py) | Sources, evidence, run results and messages | No formal migrations or tenant authorization |
| Patterns | [knowledge](../knowledge), [runner.py](../api/app/graph/runner.py) | Local case and archetype heuristics | pgvector semantic retrieval remains planned |
| Replay | [replay.py](../api/app/services/replay.py), [demo-data.ts](../web/lib/demo-data.ts) | Synthetic backend cases and bundled browser demo | Fixture values are instructional |
| Assistant | [conversation.py](../api/app/services/conversation.py), [assistant.py](../api/app/routes/assistant.py) | Scoped context, fallback replies, SSE, WAV transcription and speech | Voice requires Sarvam and browser support |
| Frontend | [page.tsx](../web/app/page.tsx), [AssistantPanel.tsx](../web/components/AssistantPanel.tsx) | Responsive dashboard, search, evidence drawer, analysis and browser print | Browser behavior depends on API availability |
| Infrastructure | [Compose](../docker-compose.yml), [site](../site) | Local four-service stack and separate static presentation | Production hosting and tenant isolation require further work |

Consult [Testing](../TESTING.md) for exercise coverage and [planning records](../planning/README.md) for original acceptance notes.
