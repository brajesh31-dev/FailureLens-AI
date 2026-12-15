# Review evidence in a saved research run

Use this workshop to follow one outcome and one rejected claim through the system without sending a research request to an external provider. It uses the Carvana **synthetic survivor control**, not an analysis of the actual company. Labels, dates, values and excerpts in the demo are illustrative; an official-looking source link does not turn them into quotations from a filing. This is an application exercise, not an investment conclusion.

## Before you start

- Use a fresh local checkout on a trusted machine. Follow the [installation guide](../INSTALLATION.md) and start the local stack in replay mode with optional provider keys unset. Check the runtime mode with the [health endpoint](../API.md). If the instance reports live or record mode, stop before starting the case.
- Select the saved Carvana card rather than searching for an arbitrary company. Leave the microphone and synthesis controls alone. Use [the replay guide](demo-and-replay.md) to distinguish the bundled browser view from a database-backed replay.
- To check the backend, run `python3 scripts/smoke.py` from the repository root. It starts the four saved cases through the local API and checks that their output routes answer. Use the run ID returned by the research endpoint to inspect a particular result. A static project page or a rendered chart alone does not verify the backend.

## Follow the outcome, then challenge a claim

| Step | Inspect | What the saved case demonstrates |
| --- | --- | --- |
| 1. Confirm identity | Carvana Co., ticker CVNA, CIK `1690820` | A normalized company identifier is more useful than ticker text for matching a saved fixture. |
| 2. Open the outcome | `distress_without_failure` in the API result | The fixture models stress but does not support bankruptcy, delisting or wind-down. A status flag is scoped to the run. |
| 3. Open the cited evidence | `E-301` and `E-302` in this run | The first excerpt describes the synthetic operating-company condition; the second describes reported actions. Neither establishes what caused recovery. |
| 4. Review the claim ledger | The assertion that debt restructuring guaranteed recovery | It is marked unsupported even though the fixture contains evidence about restructuring. A citation can relate to a topic without supporting the claim as written. |
| 5. Read the open questions | The restructuring hypothesis lacks a counterfactual; the market hypothesis lacks peer analysis | Record the missing observation instead of treating either hypothesis as established. |

The fixture source, [`fixtures/demo_cases.json`](../fixtures/demo_cases.json), is the authority for what this synthetic backend run is supposed to contain. A bundled browser fallback may present different detail. If the drawer opens but the expected key is absent, verify you are looking at the correct run and backend; do not substitute a citation from another case.

```mermaid
flowchart TD
    Saved["Saved synthetic case"] --> Run["Backend replay: record the run ID"]
    Run --> Outcome["Read outcome and cited keys"]
    Outcome --> Excerpt["Resolve each key within this run"]
    Excerpt --> Claim["Compare wording, subject, date and scope"]
    Claim --> Sufficient{"Does the excerpt support the exact statement?"}
    Sufficient -->|Yes| Limited["Record what it supports and preserve limitations"]
    Sufficient -->|No or ambiguous| Gap["Mark the gap; do not strengthen the conclusion"]
    Limited --> Report["Review report and keep the synthetic label"]
    Gap --> Report
```

## Verify the result outside the chart

Starting from the ID returned by the [synthetic run endpoint](../API.md#start-a-synthetic-run), compare the status, outcome, claim ledger and evidence response:

```sh
BASE=http://localhost:8000
RUN_ID='<the ID returned by the local replay request>'
curl --fail-with-body "$BASE/api/research/$RUN_ID"
curl --fail-with-body "$BASE/api/research/$RUN_ID/outcome"
curl --fail-with-body "$BASE/api/research/$RUN_ID/claims"
curl --fail-with-body "$BASE/api/research/evidence/E-302?run_id=$RUN_ID"
```

Wait for the local run to reach `completed` before comparing it with the fixture. If only the fallback view renders, use the [replay troubleshooting steps](demo-and-replay.md#troubleshooting-and-verification). If a report reads more confidently than its evidence, keep the original wording in a private local reproduction and identify which synthetic citation fails to support it. Do not paste API keys, transcripts, logs with identifiers or operator recordings into a public issue.

## Record what passed

A useful reproduction note records the git revision, mode, saved case, path (bundled or backend), claim and evidence key, observed result, and expected result. If testing a chart, include the metric, exact period, unit and whether the API calls it disclosed or derived. Two plotted points can be separated by missing periods; do not infer a quarter-over-quarter change from adjacency alone. See [financial methodology](financial.md) for review rules and [testing](../TESTING.md) for repository-wide checks.

When sharing a screenshot or printed report from the exercise, retain its synthetic disclosure and avoid replacing it with apparent real-world data. The app can help organize research; source context and human judgment still determine what an excerpt supports.
