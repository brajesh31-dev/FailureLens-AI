# Deployment and releases

## Hosting surfaces

GitHub Pages publishes [site/](site) under `/FailureLens-AI/`. It supports metadata, documentation and assets. Docker Compose is the local execution path for Next.js, FastAPI, PostgreSQL and Redis. The interactive application needs a browser-reachable API, including WebSocket upgrades and SSE delivery.

```mermaid
flowchart LR
    Main["main commit"] --> Validate["Build and validate static artifact"]
    Validate --> Pages["GitHub Pages"]
    Tag["Version tag"] --> Archive["Package and checksum"]
    Archive --> Release["GitHub release"]
    Release --> CDN["Verify tag-pinned CDN bytes"]
```

## Pages procedure

1. Select GitHub Actions as the repository Pages source.
2. Push to `main` or trigger [Deploy Pages](.github/workflows/deploy-pages.yml).
3. Review the validation and deployment jobs for the target commit. The job stages only the explicitly listed public pages, styles, logos and preview screenshots. The live check compares their bytes and the generated revision marker against the source commit. Research fixtures, provider recordings, backend code and credentials are not part of the Pages artifact.
4. Inspect the project URL, canonical setup page, 404 page and asset responses. GitHub project Pages live below the account host root, so the per-project robots file is available for diagnostics while crawler robots policy is resolved at the origin root.
5. If a site change regresses live checks, revert the affected commit and deploy the corrected artifact.

To validate a local build, use `python scripts/site.py --output /path/to/fresh/site`. A fresh directory prevents older files lingering in a new artifact. After deployment compare the hosted files using `python scripts/site.py --live --expected-sha FULL_COMMIT_SHA` from the matching source commit. This checks the static showcase, not the private API.

## Release procedure

Verify CI on the target SHA and synchronize both package versions. Use `v0.1.1` for the current experimental prototype patch. Push the signed-off tag to run [Release](.github/workflows/release.yml). The workflow builds the standalone Linux frontend, archives source and Compose inputs, records SHA-256 fingerprints and publishes a prerelease. Review archive membership and use `sha256sum --check SHA256SUMS` or `Get-FileHash -Algorithm SHA256` against the supplied entries.

Use a new version and tag for corrections. Review the release commit, assets, Pages contents and CDN state independently. [CDN](CDN.md)

## Full-stack prerequisites

A production deployment requires authentication and authorization for runs, evidence, conversations and WebSocket streams, TLS, restricted CORS, API rate and cost limits, protected secrets, persistent backed-up storage, schema migrations and durable task handling. Build Next.js with the verified HTTPS API base and configure proxy upgrade/streaming support. Bind internal dependencies privately and keep default development credentials out of hosted environments. Run replay smoke tests and demonstrate tenant isolation before adding live credentials.
