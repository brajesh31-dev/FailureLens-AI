# Roadmap

The [historical plan](PROJECT_PLAN.md) and [phase records](planning/README.md) retain the original acceptance context. Current source coverage is tracked in the [implementation inventory](docs/implementation-status.md).

| Candidate work | Acceptance evidence |
| --- | --- |
| Authenticated run ownership | Unauthorized requests fail for HTTP, evidence, conversations and WebSockets |
| Durable research queue | Interrupted workers resume or safely retry without duplicating output |
| Database migrations | Upgrade and rollback verified on copied PostgreSQL data |
| Citation semantics | Evaluation set measures entailment separately from token matching |
| Live provider compatibility | Bounded tests measure failures, usage and fallback through approved accounts |
| Accessibility expansion | Keyboard, zoom, assistive technology and mobile verification recorded |
| Optional retrieval infrastructure | Isolated evidence scope and reproducible comparisons with local heuristics |

Keep roadmap items separate from current behavior and release claims.
