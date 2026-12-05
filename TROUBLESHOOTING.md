# Troubleshooting

| Observation | Check | Recovery |
| --- | --- | --- |
| Compose exits before the API starts | `docker compose ps`, `docker compose logs postgres redis api` | Fix the first failed dependency or port binding |
| Native API cannot find fixtures | Working directory and `FIXTURES_DIR` | Start from `api/` or configure an absolute path |
| PostgreSQL password changes have no effect | Existing volume and user configuration | Change credentials through a database maintenance action and update the connection together |
| Frontend sees local fallback | Browser Network tab and API liveness | Correct browser-reachable origin, CORS, then rebuild frontend |
| WebSocket drops | TLS, proxy upgrade and stream status | Restore upgrade headers and confirm polling remains available |
| SEC lookup misses a company | CIK, exact company name, network and user agent | Confirm company type and filing directory, or use a saved case |
| No replay fixture | CIK and fixture file | Use a bundled case and inspect fixture mount |
| Provider rejects model | API error and allowed model list | Set a model enabled for the account and verify quotas |
| Voice controls fail | Browser permission, secure context and provider configuration | Re-enable permission or use text chat |
| Pages returns a blank route | GitHub Pages source, base path and deployment logs | Ensure workflow source and check the canonical URL |
| CDN 404 or checksum mismatch | File at exact tag and case-sensitive path | Retry propagation or use matching Pages asset |

Capture the current commit, environment mode, exact failing path and a sanitized error. Redact local database URLs and provider keys. Use [Testing](TESTING.md) to reproduce with synthetic data.
