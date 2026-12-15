# Replay, record and live modes

## Choose a mode

| Mode | Start and external dependency | Data boundary |
| --- | --- | --- |
| Bundled browser replay | Start `web/`; initial page can render without FastAPI | Frontend examples are embedded synthetic records |
| Backend replay | `DEMO_MODE=replay`, choose a saved company | FastAPI seeds company rows and loads the matching synthetic fixture |
| Live research | `DEMO_MODE=live` and a resolved company, with credentials for enabled providers | The research executor sends configured provider requests and stores results |
| Record | `DEMO_MODE=record` for deliberate local provider-response capture | Provider adapters write responses beneath the fixture path. Keep operator captures private. |

Replay API and source-built browser replay are different paths. A successful initial view only demonstrates bundled replay. To verify the full backend route, start a saved case and read its run ID from the API. A server run provides persisted state, results and conversation records.

## Walk through the sample cases

| Synthetic case | What to inspect in the dashboard |
| --- | --- |
| WeWork | Verification and evidence drawer links alongside a failure-shaped timeline |
| Bed Bath & Beyond | Distinct dated evidence and outcome, with amounts identified as replay observations |
| Bird Global | Company identity through the saved-card CIK fallback and source-linked research views |
| Carvana | Control scenario illustrating distress without a demonstrated failure outcome |

Every case has illustrative content. Real company names and public-style URLs do not authenticate fixture text. When presenting a replay, describe the application behaviour and retain the synthetic disclosure.

## Fixture structure and extensions

[demo_cases.json](../fixtures/demo_cases.json) keys cases to a company CIK. [The replay loader](../api/app/services/replay.py) rebuilds database-scoped records, including evidence, metrics, outcomes, hypotheses and claims. Preserve evidence keys when changing a scenario. A key from another case cannot ground its conclusion. Verify that both the UI fallback and backend dump describe the intended scenario when changes touch both datasets.

```mermaid
flowchart LR
    Saved["Saved company / CIK"] --> Case["Synthetic fixture"]
    Case --> Database["Run-scoped records"]
    Database --> REST
    Database --> WS["WebSocket status"]
    REST --> Browser["Dashboard and evidence drawer"]
    WS --> Browser
```

## Troubleshooting and verification

A `replay_fixture_missing` run means no entry was found for that company in the mounted fixture directory. Check the CIK and path first. A missing provider key can still affect voice even when the run originates from replay. When testing live, confirm the provider billing and rate rules and use the smallest sanctioned test. [Configuration](../CONFIGURATION.md) · [API](../API.md) · [Testing](../TESTING.md)


## When replay storage is incomplete

Record mode writes a complete response to a temporary file beside its
destination and replaces the previous fixture only once encoding has finished.
If a write is interrupted before replacement, the previous complete fixture
remains available. A missing or invalid replay fixture produces a bounded
provider-unavailable response; it does not fall back to the network.
Use the saved synthetic fixtures for routine verification and keep new
recordings in a private operator-controlled directory.
