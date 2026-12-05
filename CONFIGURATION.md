# Configuration

Set API settings in the process environment or the API working directory's `.env`. Compose injects values from its service definitions and optional root `.env`. Restart the service after configuration changes. Frontend public values are build-time inputs.

| Variable | Typical replay setting or behavior |
| --- | --- |
| `APP_ENV`, `ENVIRONMENT` | Development mode label |
| `DEMO_MODE` | Compose and examples use `replay`. Bare API default is `live`. |
| `DATABASE_URL` | Native SQLite. Compose uses PostgreSQL via psycopg. |
| `REDIS_URL` | Compose internal service URI. WebSocket progress reads the DB. |
| `CORS_ORIGINS` | Comma-separated browser origins, default `http://localhost:3000` |
| `FIXTURES_DIR` | `../fixtures` native or `/fixtures` in Compose |
| `SEC_USER_AGENT` | Replace the example contact with an appropriate identifiable contact for live access |
| `EXA_API_KEY` | API-side discovery credential |
| `CEREBRAS_API_KEY`, `CEREBRAS_MODEL` | Extraction credential and model ID |
| `OPENAI_API_KEY` | API-side reasoning credential |
| `SARVAM_API_KEY` | Server-side conversation and voice credential |
| `SARVAM_CHAT_MODEL`, `SARVAM_STT_MODEL`, `SARVAM_TTS_MODEL`, `SARVAM_TTS_SPEAKER` | Select provider-supported access and speaker settings |
| `MAX_VOICE_SECONDS`, `MAX_VOICE_BYTES` | Upper bounds for untrusted voice submissions |
| `MAX_ASSISTANT_CONTEXT_CHARS` | Assistant evidence context budget |
| `NEXT_PUBLIC_API_BASE_URL` | Browser-reachable API origin, default `http://localhost:8000` |

Keep frontend and database traffic distinct. Browsers normally cannot resolve the Compose service name `api`. Inside the network, the API must use `postgres` to reach PostgreSQL. Changing a database environment password at startup does not reinitialize an existing PostgreSQL volume.

Review effective values in [Settings](api/app/config.py), [Compose](docker-compose.yml), and [API example](api/.env.example). Never paste resolved Compose output with credentials into an issue.
