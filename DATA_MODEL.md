# Data model and persistence

[SQLAlchemy models](api/app/models.py) define tables and relationships. [db.py](api/app/db.py) creates the engine, manages request sessions and initializes tables. Compose uses PostgreSQL with a persistent volume. Native development defaults to SQLite.

| Model | Purpose |
| --- | --- |
| Company | Canonical identity, CIK, ticker and status |
| ResearchRun | Company association, state, timings, progress map and reported errors |
| Source | Provenance and published document metadata |
| Evidence | Run-linked excerpt, source link, offsets and short evidence key |
| Event | Dated timeline item and citation identifiers |
| Metric | Period, value, unit, kind and evidence |
| OutcomeAssessment | Outcome, rationale, confidence and evidence |
| Inflection | Candidate turn, magnitude, explanation and citations |
| Hypothesis | Candidate explanation and evidence for/against |
| Claim | Text, cited evidence and verification result |
| Conversation | Run association and metadata |
| ConversationMessage | Role, text and citation metadata |

```mermaid
erDiagram
    COMPANY ||--o{ RESEARCH_RUN : researched_in
    RESEARCH_RUN ||--o{ EVIDENCE : collects
    SOURCE ||--o{ EVIDENCE : quoted_in
    RESEARCH_RUN ||--o{ EVENT : contains
    RESEARCH_RUN ||--o{ METRIC : measures
    RESEARCH_RUN ||--o{ HYPOTHESIS : evaluates
    RESEARCH_RUN ||--o{ CLAIM : validates
    RESEARCH_RUN ||--o{ CONVERSATION : grounds
    CONVERSATION ||--o{ CONVERSATION_MESSAGE : contains
```

Short evidence keys are scoped to a run. Citation lists store references in serialized structures. Verify application-level references on import and preserve run ownership context when reading any record.

Table creation can initialize an empty database. It does not manage production schema alterations or rollback. Plan a versioned migration and a tested restore before introducing structural changes. Redis pub/sub and pgvector similarity retrieval remain out of current implementation scope. [Operations](OPERATIONS.md)

## Table constraints and storage details

| Table | Integrity contract | Query or read behavior |
| --- | --- | --- |
| `companies` | UUID primary key and unique non-null CIK values | Search by legal name, ticker or CIK |
| `runs` | References a company. State and node status update over time. | Status and snapshots read by run ID |
| `sources` | Unique run and source-content-hash pair | Read publisher, URL, title and source type through evidence |
| `evidence` | Unique run and short evidence key; references a source and run | Resolve UUID directly or short key within a run |
| `events` | Stores date precision and confidence alongside JSON citation IDs | Timeline clients preserve date and evidence context |
| `metrics` | Period, unit, value and disclosed/derived label | Chart formats selected types while the REST result retains stored unit |
| `outcomes` | One row per run | Outcome status, rationale, confidence and cited identifiers |
| `inflections` | Candidate period and metric with citation references | Ranked or displayed as turning points |
| `hypotheses` | Descriptions and support, contrary evidence and missing items | Interpreted alongside competing candidates |
| `claims` | Evidence IDs and verification result | Frontend distinguishes supported from removed candidates |
| Conversations and messages | Messages reference a conversation and conversations reference a run | Assistant turns reuse the run context and message IDs |

Use [models.py](api/app/models.py) for exact field names and lengths. Most run-level relation lookups use indexed foreign keys. A JSON list of citation keys is a logical relation and does not imply a database foreign-key constraint for each member.

## Distinguish lookup from research state

- Company resolution can store identity before creating a run.
- Each submitted research request has its own run and result artifacts.
- Replay rebuilds artifacts from a deterministic fixture without live discovery.
- The live runner writes source, evidence and report artifacts after the graph completes or reaches limits.
- The assistant adds persisted dialogue without rewriting financial points or the hypothesis list.

Do not infer message ownership from a known run ID. The current local prototype is meant for a trusted operator. When building a hosted service, enforce both run and conversation authorization.

## Diagnose missing artifacts

1. Read `/api/research/{run_id}` to identify run and terminal state.
2. Compare the expected artifact route against the [API contract](API.md).
3. Read specific evidence through the same run scope.
4. For a replay error, compare the CIK to the fixture index.
5. For a live partial result, inspect node status and the configured provider errors.
6. Confirm persistence by reading a previously captured run ID after a restart.

## Backup and schema change verification

Create a copy or export in a private environment. Record the build or tag used for the application and the database type and version. Start with an empty staging database when rehearsing setup. Validate schema compatibility separately from data content, then restore the checked backup and exercise anonymized or synthetic reads.

A migration test should show that old and new fields round-trip, foreign keys remain valid, and planned rollback is rehearsed. Use [Operations](OPERATIONS.md) for backup and recovery steps.
