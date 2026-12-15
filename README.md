![FailureLens AI — Evidence-Driven Business Failure Intelligence](site/banner.svg)

# FailureLens AI

[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![CI](https://github.com/brajesh31-dev/FailureLens-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/FailureLens-AI/actions/workflows/ci.yml)

FailureLens AI links public-company timelines, evidence-driven financial analysis and competing explanations to source excerpts. Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev.

[🌐 Project site](https://brajesh31-dev.github.io/FailureLens-AI/) · [📖 Documentation](docs/README.md) · [🧪 Replay workshop](docs/evidence-review.md) · [Releases](https://github.com/brajesh31-dev/FailureLens-AI/releases)

## Contents

- [Research workflow](#research-workflow)
- [Run the prototype](#run-the-prototype)
- [Architecture and implementation](#architecture-and-implementation)
- [Trace a result to its source](#trace-a-result-to-its-source)
- [Integrate with the runtime](#integrate-with-the-runtime)
- [Understand startup and persistence](#understand-startup-and-persistence)
- [Resolve common setup errors](#resolve-common-setup-errors)
- [Validation and publication](#validation-and-publication)
- [Maintainer and license](#maintainer-and-license)

## Research workflow

1. Select a saved case or resolve a U.S. public company using its name, ticker or CIK.
2. Open the outcome card and follow its evidence before interpreting financial distress.
3. Compare filing-derived observations against calculated changes in the chart and inspect evidence identifiers for timing and units.
4. Read the chronology and compare support and counterevidence for competing hypotheses.
5. Ask the evidence-scoped assistant about this run and review its references. Speech capture and playback depend on browser permissions and available Sarvam configuration.
6. Open Final report and use the browser print action.

**Synthetic replay fixtures demonstrate application behavior and are not real investment research.** WeWork, Bed Bath & Beyond, Bird Global and Carvana represent demonstration scenarios. The fixture's labels, amounts and evidence snippets remain synthetic even when the company is real.

![Desktop screenshot of the FailureLens AI synthetic replay dashboard](site/screenshots/final-desktop.png)

Try the [saved-case workshop](docs/evidence-review.md) to trace an outcome and a rejected claim to their synthetic evidence before configuring any live providers.

Local screenshots from the working dashboard: [tablet](site/screenshots/final-tablet.png) · [mobile](site/screenshots/final-mobile.png).

## Run the prototype

Install Docker with Compose v2 and start the daemon. From the repository root:

```sh
docker compose config --quiet
docker compose up --build -d
docker compose ps
curl --fail http://localhost:8000/healthz
```

On Windows use `curl.exe`. Open `http://localhost:3000`, select a saved company and inspect the Analysis and Final report views. `docker compose down` stops services and retains the PostgreSQL volume. See [installation](INSTALLATION.md) for native Python and Node instructions and [configuration](CONFIGURATION.md) for the provider variables.

## Architecture and implementation

```mermaid
flowchart LR
    Browser --> Dashboard["Next.js dashboard"]
    Dashboard -->|"HTTP, SSE and WebSocket"| API["FastAPI"]
    API --> DB["SQLAlchemy / PostgreSQL or SQLite"]
    API --> Replay["Synthetic fixtures"]
    API --> Graph["LangGraph live research"]
    Graph --> SEC["SEC EDGAR"]
    Graph --> Exa
    Graph --> Cerebras
    Graph --> OpenAI
    Graph --> Cases["Local case library"]
    API --> Sarvam["Sarvam chat and voice"]
```

| Area | Behavior |
| --- | --- |
| Company and evidence | Saved company resolution, optional SEC lookup, filing facts and evidence excerpts |
| Research graph | Parallel events and metrics branches, assessment, inflections, hypothesis generation, criticism and bounded revisions |
| Financial methodology | Disclosed values, calculated ratios, outcome rules and rolling MAD turning points |
| Evidence checks | Run-scoped citation resolution and numeric token checks before report assembly |
| Dashboard | Timeline, outcomes, chart, verification ledger, evidence drawer, comparison cases and report |
| Assistant | Evidence-constrained text conversation, SSE delivery, optional transcription and speech |
| Persistence | SQLAlchemy tables, Compose PostgreSQL, native SQLite support and database-backed progress |
| Prototype boundaries | Durable job queue, Redis pub/sub, vector search, migrations and tenant isolation remain outside the implemented prototype |

Read the [architecture](architecture.md), [implementation inventory](docs/implementation-status.md), [API](API.md), [financial method](docs/financial.md) and [AI model guide](AI_MODELS.md).

## Trace a result to its source

The dashboard puts outcome, timeline, financial record and candidate explanations in the same run. They answer different research questions.

| Panel | What it answers | How to review it |
| --- | --- | --- |
| Outcome | What reported classification can the run support? | Inspect the evidence attached to the outcome and the confidence shown. |
| Timeline | When did the research context change? | Read the dated event and follow its citations. Confirm the period and original source. |
| Financial record | What changed across the observed reporting periods? | Compare units and the original tags, then distinguish disclosed from derived points. |
| Turning points | Which changes stand out relative to the preceding baseline? | Check the history and other changes around the same period. |
| Hypotheses | Which explanations fit some of the evidence? | Read support, counterevidence and missing information together. |
| Verification ledger | Which candidate factual assertions passed the stored guards? | Confirm that the cited numeric tokens describe the same company, date and units. |
| Comparison cases | What earlier patterns resemble this run? | Review explicit differences before using a comparison. |

Start with the outcome card and a single citation. In the evidence drawer, read the excerpt and open the approved source address when a link is available. Return with Escape or the close button. Compare the source statement with the precise wording of the hypothesis. A dated filing can support an event while leaving its causes uncertain. Where the data are thin, record what would change the decision.

### Financial measures and revisions

The backend gathers a bounded sample of selected standard SEC Company Facts tags. Financial points include a reporting period, canonical metric name, numeric value and source evidence. The frontend formats amounts for presentation. The API retains the underlying metric and its unit.

```text
Disclosed operating cash flow   -20 USD
Derived cash burn                20 USD
Subsequent operating cash flow  -30 USD
Change ratio                    -0.50
```

These are illustrative values, independent from the synthetic companies in the fixture. The period-change formula divides by the magnitude of the prior point. A zero prior value bypasses the calculation. Use the financial guide for baseline length, MAD threshold, missing observations and distinctions between filing-period and calendar-period comparisons.

A research revision is internal to a single run. The verification node can send the state back through proposal and criticism. A new browser submission creates a separate run. Keep the original run ID when comparing the report and evidence so short citation labels resolve in the intended context.

## Integrate with the runtime

### Browser and backend connection

The browser reaches the API directly. With Compose on one machine, the user-facing API URL is `http://localhost:8000`. Container service names are used for internal traffic, including the API connection to `postgres`. A deployed frontend must be built with its HTTPS API URL and the API must allow that frontend origin.

API authentication and rate limits are prerequisites for any shared deployment. This prototype uses persistent storage without tenant authorization. Run it locally or inside a trusted boundary and keep service credentials server-side.

### Work with an API run

1. Query `GET /api/companies/search?q=bird`.
2. Read `results[0].id` and confirm its CIK matches your intended case.
3. Submit the ID to `POST /api/research` with `use_replay: true` for a saved fixture.
4. Use the response's `id` to poll `GET /api/research/{id}` or connect to `/ws/research/{id}`.
5. On completion, fetch outcome, timeline, financials, hypotheses, patterns, claims and report as needed.
6. Fetch `/api/research/evidence/{evidence_id}?run_id={id}` to review an individual excerpt.

FastAPI offers the interactive reference at `/docs` and the machine-readable contract at `/openapi.json`. The REST schema, WebSocket messages, assistant SSE and voice errors are described in [API.md](API.md).

### Use text or voice

Select the Analysis view, then ask a question tied to the report's sources. To check the answer, open each cited excerpt. For voice input, grant browser microphone permission and record a short turn. The assistant UI converts the recording to the bounded WAV format, and the API forwards it for transcription when configured. The response's speech action requests synthesized audio for an existing assistant message. Text remains available when microphone support or provider access fails.

The [privacy guide](PRIVACY.md) identifies stored data and provider transfers. Use demonstration text and audio when evaluating the prototype. Keep private conversations and raw recordings out of Git.

## Understand startup and persistence

```mermaid
sequenceDiagram
    participant Browser
    participant API as FastAPI
    participant Store as SQLAlchemy storage
    participant Task as Replay or LangGraph
    Browser->>API: POST research
    API->>Store: Commit queued run
    API-->>Browser: Accepted with run ID
    API->>Task: Run background task
    Task->>Store: Update progress and results
    Browser->>API: GET results or read progress socket
    API-->>Browser: Run-scoped data
```

Use `docker compose ps` to check healthy dependencies. After a restart, read a previous run ID to confirm persistence. Compose preserves PostgreSQL data on normal shutdown. The [operations guide](OPERATIONS.md) covers recovery and the [Docker guide](DOCKER.md) describes service health and networking.

For native setup, activate a Python 3.11 environment from `api/` and start Uvicorn, then run Next.js from `web/`. The native database defaults to SQLite and does not require PostgreSQL for a quick replay. See [Installation](INSTALLATION.md) for PowerShell and POSIX examples.

## Resolve common setup errors

| Symptom | First check |
| --- | --- |
| A saved case shows only initial browser data | Confirm the API health route and the browser's network origin. |
| A live search returns no results | Confirm that live mode is active, then check company type, CIK and SEC configuration. |
| A run ends with limits | Inspect the terminal status, stage error and provider configuration. |
| An evidence address is shown as text | Review the displayed origin before opening it separately. |
| The assistant shows missing data | Check that the selected run has completed and has approved evidence. |
| An address in a fixture no longer resolves | Treat it as synthetic provenance and inspect a real filing independently when needed. |
| A release asset cannot be verified | Compare the file to the exact released tag and check the uploaded SHA-256 sums. |

See [Testing](TESTING.md) for reproducible commands and [Troubleshooting](TROUBLESHOOTING.md) for recovery by subsystem.


## Validation and publication

Run `pytest --cov=app` and `ruff check .` from `api/` after installing `.[dev]`. Run `npm ci`, `npm run typecheck`, `npm test` and `npm run build` from `web/`. From the root, `python scripts/smoke.py` checks all four cases against an already running replay API. [Testing guide](TESTING.md)

The [public Pages site](https://brajesh31-dev.github.io/FailureLens-AI/) contains project documentation. The original dashboard runs with the FastAPI service through Compose. The [deployment guide](DEPLOYMENT.md) covers Pages, release artifacts and hosting prerequisites. Use [CDN asset paths](CDN.md) with an exact published tag and verify the bytes against the source tag.

<!-- status:start -->

## Repository status

- 87 tracked Markdown files · 0 stars · 0 forks
- Backend: [success (d7ec97b2)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/49495998632/job/152374048411)
- Frontend: [success (d7ec97b2)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/49495998632/job/152374048959)
- Docker: [success (d7ec97b2)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/49495998632/job/152374048721)
- Pages: [success (d7ec97b2)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/49495998695)
- Release: [v0.1.1](https://github.com/brajesh31-dev/FailureLens-AI/releases/tag/v0.1.1)
- CDN: [success (8e4372b7)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/47531051898)

<!-- status:end -->

## Maintainer and license

Brajesh Kumar works with AI, software engineering, full-stack products and developer experience. [GitHub](https://github.com/brajesh31-dev) · [Portfolio](https://brajesh31.com) · [LinkedIn](https://www.linkedin.com/in/brajesh-kumar-9b58651a8) · [X](https://x.com/lord_Brajesh) · [YouTube](https://www.youtube.com/@lifebetweencommit)

[MIT License](LICENSE) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Research disclaimer](DISCLAIMER.md)
