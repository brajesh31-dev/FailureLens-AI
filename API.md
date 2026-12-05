# FastAPI reference

Open `http://localhost:8000/docs` for interactive OpenAPI or fetch `/openapi.json` for exact JSON schemas. The REST prefix defaults to `/api`. The WebSocket route uses `/ws`. [Routes](api/app/routes) · [Pydantic models](api/app/schemas.py)

| Method and path | Request and result |
| --- | --- |
| GET `/` | Service name and health/docs discovery URLs |
| GET `/healthz` | Simple process liveness result |
| GET `/api/health` | Health and runtime mode |
| GET `/api/companies/search?q=bird` | `CompanySearchResponse` with a `results` list |
| POST `/api/research` | `ResearchStartRequest` to HTTP 202 and `ResearchStartResponse` |
| GET `/api/research/{run_id}` | `ResearchStatusResponse` including state, node statuses and errors |
| GET `/api/research/{run_id}/timeline` | Event items |
| GET `/api/research/{run_id}/financials` | Metric items with units and disclosed/derived kind |
| GET `/api/research/{run_id}/outcome` | Evidence-linked outcome |
| GET `/api/research/{run_id}/inflections` | Turning-point items |
| GET `/api/research/{run_id}/hypotheses` | Hypothesis items and evidence references |
| GET `/api/research/{run_id}/claims` | Claim verification items |
| GET `/api/research/{run_id}/patterns` | Archetype and comparison result |
| GET `/api/research/{run_id}/report` | Markdown result |
| GET `/api/research/evidence/{evidence_id}` | Excerpt and source data, with optional `run_id` query parameter for short keys |
| POST `/api/research/{run_id}/assistant/messages` | Text, optional conversation ID and language, returning SSE |
| POST `/api/research/{run_id}/assistant/transcriptions` | Multipart audio and language, returning transcript JSON |
| POST `/api/research/{run_id}/assistant/speech` | Stored answer message reference, returning audio |
| WS `/ws/research/{run_id}` | Progress messages while the connection is open |

## Start a synthetic run

```sh
curl -sS 'http://localhost:8000/api/companies/search?q=bird'
curl -sS -H 'Content-Type: application/json' \
  -d '{"company_id":"bird","cik":"1577967","use_replay":true}' \
  'http://localhost:8000/api/research'
```

Read `id` from the response and use it for status and artifact requests. For a resolved live company, pass its database ID. CIK fallback resolves saved rows when the client uses a bundled short identifier. A missing company or result resource yields 404. Pydantic rejects malformed input with 422. A successful 202 means the background task was accepted. Poll for its terminal state before loading all outputs.

## Streams and voice

Progress messages use `{"type":"research.status","data":{...}}`. An unknown run yields an error event. The browser switches to status polling when the WebSocket fails. SSE frames use named assistant events, including `assistant.text.delta` and `assistant.final` with citations. Treat the stream as a sequence of frames rather than a JSON body.

Voice accepts bounded 16 kHz mono WAV. Unsupported input MIME returns 415, oversized audio returns 413, malformed or overlong audio returns 422 and missing voice configuration can return 503. Upstream provider errors can return 502. Speech synthesis uses a stored assistant reply. Keep text chat usable when provider or microphone permissions fail.

Use the API on a trusted local machine. CORS restricts browser origin access and leaves run authorization, user isolation and abuse controls to a deployment that adds those protections. [Security](SECURITY.md)
