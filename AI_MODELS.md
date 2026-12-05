# AI models and LangGraph

## Research sequence

[workflow.py](api/app/graph/workflow.py) defines nodes and bounded transitions. [runner.py](api/app/graph/runner.py) binds live handlers and persists results. Replay loads saved data and follows a separate route through [replay.py](api/app/services/replay.py).

```mermaid
flowchart TD
  resolve_company --> collect
  collect --> extract_events
  collect --> compute_financials
  extract_events --> assess_outcome
  compute_financials --> assess_outcome
  assess_outcome --> detect_inflections
  detect_inflections --> propose_hypotheses
  propose_hypotheses --> critic
  critic --> verify_claims
  verify_claims -->|"Blockers and fewer than two revisions"| propose_hypotheses
  verify_claims --> match_patterns --> write_report
```

[RunState](api/app/graph/state.py) defines partial stage outputs and the status-map reducer. Parallel branches update independent state keys. The runner persists stage snapshots for REST and WebSocket consumers. A node wrapper records errors and failed status, which can leave a partial result for diagnosis.

## Provider roles

| Adapter | Responsibility | Settings |
| --- | --- | --- |
| [SEC](api/app/providers/sec.py) | Public-company directory, filings and company facts | `SEC_USER_AGENT` and SEC endpoints |
| [Exa](api/app/providers/exa.py) | Discovery | `EXA_API_KEY` |
| [Cerebras](api/app/providers/cerebras.py) | Structured extraction | `CEREBRAS_API_KEY`, `CEREBRAS_MODEL` |
| [OpenAI](api/app/providers/openai.py) | Research reasoning | `OPENAI_API_KEY` |
| [Sarvam](api/app/providers/sarvam.py) | Evidence-scoped conversation, STT and TTS | Key, three models and optional speaker |

Check provider availability, quotas and model access before bounded live validation. Keep credentials API-side. A failed request can yield less evidence, failed stages or a conservative fallback. Inspect run status and the evidence set after each live trial.

## Conversation and voice

[ConversationService](api/app/services/conversation.py) assembles a bounded run context, persists dialogue and validates returned citations. The API sends formatted SSE events. The browser encodes requested audio to 16 kHz mono WAV. The API checks bounds, sends the recording for transcription, and returns text. Speech uses the stored assistant reply rather than accepting arbitrary synthesis text.

```mermaid
sequenceDiagram
  Browser->>API: Submit WAV
  API->>Sarvam: Request transcription
  API-->>Browser: Return transcript
  Browser->>API: Submit question
  API-->>Browser: SSE answer and citations
  Browser->>API: Request audio for reply message
  API-->>Browser: Audio response
```

Treat provider content and cited documents as untrusted. Citation checks provide a reference and numeric guard. Review semantics, provenance and contrary evidence before drawing conclusions. Routine CI should use replay and mocks. [Configuration](CONFIGURATION.md) · [Security](SECURITY.md)
