# Security policy

Report a suspected issue through the repository's private vulnerability reporting option where available, or contact the maintainer privately. Include affected version and impact. Share sanitized logs and privately coordinated evidence. Keep credentials, run data and recordings out of public issues. [Maintainer](MAINTAINERS.md)

| Boundary | Current behavior | Hosting requirement |
| --- | --- | --- |
| HTTP and WebSocket | Prototype routes lack user identity and run ownership checks | Authorize every run artifact, assistant action and stream |
| Browser origins | Configured CORS allowlist | Exact HTTPS origins and independent authentication |
| Runtime dependencies | Loopback host bindings and internal Compose networking | Private database and Redis, rotated credentials, per-service privileges |
| Provider access | API reads credentials from environment | Secret store, egress controls, quotas and log redaction |
| External evidence | Filing and discovery content may enter provider prompts | Treat input as untrusted and inspect outputs and links |
| Audio | MIME, byte, duration and format checks at API boundary | Proxy upload bounds, timeouts, authentication and rate limits |
| Publication | Static artifact built from site files | Keep secrets, run data and transcripts outside source and artifacts |

## Threat model

A run identifier addresses stored results but does not establish ownership. CORS governs browsers and leaves scripts and direct requests outside that control. Unauthorized access or repeated calls could expose results and consume provider budgets. Keep the active prototype on a trusted loopback environment.

Avoid adding arbitrary remote fetch endpoints. Existing providers use configured service endpoints. When adding any operator-controlled host or remote evidence fetch, validate HTTPS destinations and redirects and block access to loopback, link-local addresses and private service networks. Normalize user input and verify scope before fetching. React renders text safely in standard text nodes. Keep provider HTML out of raw HTML injection and validate external link origins. The evidence drawer links approved filing and investor-relations origins and displays other addresses as text.

Separate document instructions from application instructions. Citation and numeric checks limit unsupported outputs but leave model and semantic risk. Keep local validation mocked and use sanitized synthetic inputs. Review pinned dependencies, base images, workflow permissions and cache boundaries before releases.

## Incident response

1. Remove exposure and preserve sanitized timelines.
2. Rotate affected credentials and review provider usage and billing.
3. Identify run and conversation scope without sharing private payloads.
4. Reproduce defensively using synthetic fixture inputs and resolve the cause.
5. Validate affected paths and publish a corrected version where applicable.
