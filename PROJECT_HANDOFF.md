# Project handoff

## Entry points

Use [Installation](INSTALLATION.md) for replay, [Architecture](architecture.md) for component dependencies and [Testing](TESTING.md) for regression checks. Maintain public assets under `site/`, application assets under `web/public/` and live business logic under `api/app/`.

## Delivery

1. Inspect Git status and preserve unrelated changes.
2. Verify affected features through normal entry points using replay or mocks.
3. Run full CI for deployable revisions and check the selected commit.
4. Deploy the static Pages artifact and verify actual HTTPS content.
5. For releases, align versions, tag the exact verified revision and check artifact checksums and CDN bytes.
6. Keep README status automation restricted to its markers and retain workflow SHAs for verification context.

Read [Security](SECURITY.md) and [Operations](OPERATIONS.md) before enabling any public API access. Prototype prerequisites remain tracked in [Roadmap](ROADMAP.md). Historical acceptance lives in [planning](planning).
