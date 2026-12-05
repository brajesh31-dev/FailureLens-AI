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

[RunState](api/app/graph/state.py) defines partial stage outputs and the status-map reducer. Parallel branches update independent state keys. The current critic handler is a pass-through. Verification drives bounded retries, and live semantic critique remains limited. The runner persists stage snapshots for REST and WebSocket consumers. A node wrapper records errors and failed status, which can leave a partial result for diagnosis.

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

## Node inventory and diagnosis

| Node | Inputs | What to inspect when partial |
| --- | --- | --- |
| `resolve_company` | Stored company ID, CIK and ticker | Identity mismatch or missing stored company |
| `collect` | SEC facts/submissions and optional discovery | Provider permissions, timeouts, missing CIK and source completeness |
| `extract_events` | Text labeled with run evidence keys | Missing event dates, unrecognized citations, provider response shape |
| `compute_financials` | Disclosed metric entries | Missing or unmatched tags, malformed periods and units |
| `assess_outcome` | Events and financial stress | Verified, cited event support and pressure indicators |
| `detect_inflections` | Comparable period points | Too few changes, zero MAD or values below threshold |
| `propose_hypotheses` | Bounded evidence excerpts | Missing reasoning key, citation validation or absent model response |
| `critic` | Proposed state | Current pass-through leaves critique to the other checks and human review |
| `verify_claims` | Candidate text, citation keys and excerpt contents | No citations, missing IDs or unmatched numerical assertions |
| `match_patterns` | Outcome, events, applied mechanisms and local cases | Heuristic similarity and explicit differences |
| `write_report` | Verified claims and available artifacts | Incomplete input should surface in run state and limitations |

## Output handling

[OpenAIProvider](api/app/providers/openai.py) uses the configured reasoning credentials with an adapter default model of `gpt-4.1-mini`. It requests a structured JSON object in hypothesis generation. The runner bounds context to selected evidence and caps hypotheses, claims and missing-information lists. A returned support key must be available in the supplied context. Counterevidence references also stay within the same evidence set.

Cerebras receives identified excerpts and is asked to return dated events and citation keys. Event rows with no date, description or applicable citation are discarded. These structural checks are useful to enforce provenance. Independent semantic verification of the source statement remains necessary.

Use the verification ledger for both supported and removed claims. The graph gives later report nodes only approved claims and carries rejected claims separately for summary counts. The revision limit applies to blockers in the current graph execution. A fresh POST starts a separate run.

## Cost and recording

The [request cache](api/app/providers/cache.py) hashes normalized provider payloads. Replay expects previously saved responses and raises a provider-unavailable condition if absent. Saved research case loading is a separate path. Record mode can write raw provider responses. Keep these captures local and outside publication assets. Read-only Compose fixture mounts suit replay and ordinary local demos. Record deliberately in a writable, private directory if needed.

An operator should use provider quota controls and select bounded test inputs. Keep credentials and unknown provider payloads out of issue reports, screenshots and release archives. Model availability depends on the provider account, so use configuration defaults as settings to inspect when diagnosing failures. [Replay and live modes](docs/demo-and-replay.md)
