![FailureLens AI — Evidence-Driven Business Failure Intelligence](site/banner.svg)

# FailureLens AI

[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![CI](https://github.com/brajesh31-dev/FailureLens-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/FailureLens-AI/actions/workflows/ci.yml)

FailureLens AI links public-company timelines, evidence-driven financial analysis and competing explanations to source excerpts. Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev.

[Project site](https://brajesh31-dev.github.io/FailureLens-AI/) · [Documentation](docs/README.md) · [Releases](https://github.com/brajesh31-dev/FailureLens-AI/releases)

## Contents

- [Research workflow](#research-workflow)
- [Run the prototype](#run-the-prototype)
- [Architecture and implementation](#architecture-and-implementation)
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

## Validation and publication

Run `pytest --cov=app` and `ruff check .` from `api/` after installing `.[dev]`. Run `npm ci`, `npm run typecheck`, `npm test` and `npm run build` from `web/`. From the root, `python scripts/smoke.py` checks all four cases against an already running replay API. [Testing guide](TESTING.md)

The [public Pages site](https://brajesh31-dev.github.io/FailureLens-AI/) contains project documentation. The original dashboard runs with the FastAPI service through Compose. The [deployment guide](DEPLOYMENT.md) covers Pages, release artifacts and hosting prerequisites. Use [CDN asset paths](CDN.md) with an exact published tag and verify the bytes against the source tag.

<!-- status:start -->

## Repository status

- 84 tracked Markdown files · 0 stars · 0 forks
- Backend: [success (1024d4d6)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/47517624815/job/145666587005)
- Frontend: [failure (1024d4d6)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/47517624815/job/145666587277)
- Docker: [failure (1024d4d6)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/47517624815/job/145666587210)
- Pages: [success (30955047)](https://github.com/brajesh31-dev/FailureLens-AI/actions/runs/47517517137)
- Release: Unpublished
- CDN: No completed run

<!-- status:end -->

## Maintainer and license

Brajesh Kumar works with AI, software engineering, full-stack products and developer experience. [GitHub](https://github.com/brajesh31-dev) · [Portfolio](https://brajesh31.com) · [LinkedIn](https://www.linkedin.com/in/brajesh-kumar-9b58651a8) · [X](https://x.com/lord_Brajesh) · [YouTube](https://www.youtube.com/@lifebetweencommit)

[MIT License](LICENSE) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Research disclaimer](DISCLAIMER.md)
