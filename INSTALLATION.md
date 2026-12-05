# Installation

## Docker on Windows, macOS and Linux

1. Windows and macOS users can use Docker Desktop. Launch the daemon and confirm the Compose plugin with `docker compose version`. Linux users can use Docker Engine and the Compose plugin with an account granted daemon access.
2. Open a terminal at the repository root. `docker compose config --quiet` checks interpolation without displaying resolved secrets.
3. Run `docker compose up --build -d`. Confirm all services appear with `docker compose ps`.
4. Open `http://localhost:3000`. The API liveness endpoint is `http://localhost:8000/healthz`. Pick a saved synthetic case.
5. Use `docker compose logs api web` if a service exits. Stop with `docker compose down` to retain data.

Compose defaults to replay mode. A root `.env` is optional. If you need custom settings, copy `.env.example` and keep actual keys out of Git. When changing the browser API endpoint rebuild the frontend image so its bundle receives the new value.

## Native Python API

Use Python 3.11 and run from `api/` so relative fixture and SQLite paths resolve. On Windows PowerShell:

```powershell
Set-Location api
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[dev]'
$env:DEMO_MODE = 'replay'
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

On Linux or macOS:

```sh
cd api
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
DEMO_MODE=replay python -m uvicorn app.main:app --reload
```

The native default creates `api/data/reverse_failure.db`. Run commands with a separate `DATABASE_URL` for an isolated dataset. A native Redis server is unnecessary for basic synthetic replay.

## Native Next.js dashboard

Start a second terminal from the repository root, change to `web/` and run:

```sh
npm ci
npm run dev
```

Browser requests use `http://localhost:8000` unless configured otherwise. Set the API origin in `web/.env.local` and include the frontend origin in the API CORS allowlist if you change either origin. Inspect network requests, then retry a saved case. [Configuration](CONFIGURATION.md) · [Troubleshooting](TROUBLESHOOTING.md)
