# Testing and verification

## Local commands

From `api/`, run `python -m compileall -q app`, `ruff check .`, then `pytest --cov=app --cov-report=term-missing`. Install `.[dev]` first. Test settings isolate the database and mock provider calls. From `web/`, run `npm ci`, `npm run typecheck`, `npm test`, `npm run build` and `npm audit`.

| Surface | Source or check |
| --- | --- |
| Derived metrics, outcome decisions and claim guards | [test_analysis.py](api/tests/test_analysis.py) |
| LangGraph stage execution and revision behavior | [test_graph.py](api/tests/test_graph.py) |
| Replay research reads and grounded assistant | [test_api_replay.py](api/tests/test_api_replay.py) |
| Fixture load and conversation bounds | [test_replay_and_conversation.py](api/tests/test_replay_and_conversation.py) |
| SEC search and Sarvam provider contracts | [test_sec_lookup.py](api/tests/test_sec_lookup.py), [test_sarvam_provider.py](api/tests/test_sarvam_provider.py) |
| Browser client data transforms and local fallback | [api.test.ts](web/lib/api.test.ts), [demo-data.test.ts](web/lib/demo-data.test.ts) |
| Running stack and four replay cases | [smoke.py](scripts/smoke.py), [CI](.github/workflows/ci.yml) |
| Public site | [site.py](scripts/site.py) |

## Browser checks

At desktop, tablet and mobile sizes, verify search, company selection, status, evidence drawer, chart, navigation, report printing and keyboard reachability. After the baseline capture, compare views using the same viewport and replay scenario. Record console errors, network failures and the selected case. Check empty and unavailable states independently of healthy views.

Live provider verification requires separately authorized accounts and quotas. A mocked transcription validates response and error handling. A microphone trial needs browser permissions and a working provider. Record the provider/model, exact operation, fixture or test data, and actual result.
