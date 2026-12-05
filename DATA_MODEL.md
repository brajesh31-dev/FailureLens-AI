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
