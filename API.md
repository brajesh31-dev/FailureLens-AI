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
| GET `/api/research/{run_id}/report` | JSON report object |
| GET `/api/research/evidence/{evidence_id}` | Excerpt and source data, with optional `run_id` query parameter for short keys |
| POST `/api/research/{run_id}/assistant/messages` | Text, optional conversation ID and language, returning SSE |
| POST `/api/research/{run_id}/assistant/transcriptions` | Multipart WAV in the file field, returning transcript JSON |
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

## Request schemas and response handling

### Research request

| Field | Required | Details |
| --- | --- | --- |
| `company_id` | Yes | Identifier returned by search. Saved cards can submit a bundled ID with CIK. |
| `cik` | No | String of one to ten characters, used for lookup fallback when the company ID is absent in storage |
| `use_replay` | No | Defaults to false; server replay mode also selects fixture execution |

Successful submission returns `id`, `state` and `company`. Status returns requested run ID, company ID, state, per-node status, optional cost and error fields, and timestamps. Clients should handle additional keys for forward compatibility. Watch for `completed`, `completed_with_limits`, and `failed`. In limited completion, some output endpoints can return partial or empty output.

### Read outputs and material

```sh
BASE=http://localhost:8000
RUN_ID='<run id returned by POST>'
curl --fail-with-body "$BASE/api/research/$RUN_ID"
curl --fail-with-body "$BASE/api/research/$RUN_ID/outcome"
curl --fail-with-body "$BASE/api/research/evidence/E-001?run_id=$RUN_ID"
```

Short citation keys have meaning within a run. Evidence responses include excerpt, quote, provenance offsets and source metadata. Preserve explicit units in metric JSON. Re-render the timeline or report after the terminal snapshot rather than assuming a complete POST body. The report contains a structured `report` object and can be absent until a task writes it.

### Assistant text and speech

```sh
curl -N --fail-with-body -H 'Content-Type: application/json' \
  -d '{"text":"What did the cited evidence support?","language":"en"}' \
  "$BASE/api/research/$RUN_ID/assistant/messages"
```

Keep the returned conversation ID with follow-up turns. Use the final frame's message ID for speech. A failed assistant call can be retried with the original question after checking whether a turn was already persisted. The response is not guaranteed to be token-by-token.

The multipart transcription request uses field `file`. The route detects language through the configured provider. After checking MIME, the server reads at most its configured byte allowance plus one byte. Then it validates the WAV and duration. `/assistant/speech` accepts a stored message ID. Read [Privacy](PRIVACY.md) before sending real audio or text.

### Operational examples

| Result | Client action |
| --- | --- |
| 202 and queued/running | Retain run ID and observe progress |
| 404 company | Refresh company search and use a valid concrete identity |
| 404 for an evidence key | Check run scope, key spelling and whether results are persisted |
| 422 request validation | Inspect FastAPI validation details and send the declared field types |
| 503 voice unavailable | Continue with text and inspect provider configuration |
| 502 from voice provider | Check upstream state and quotas before retrying |

Request rate controls, authorization and tenant isolation belong at the application and hosting boundaries. A valid identifier alone does not mean a caller should have access in a hosted deployment.
