# Changelog

## v0.1.1

Maintenance prerelease. CDN verification now uses the exact released Git object, so Windows checkout line endings cannot change the expected asset bytes. Updated GitHub Actions pins use the supported runner runtime. The original application remains an experimental prototype. Production authorization, migrations and hosted provider validation are separate prerequisites.

See the [testing guide](TESTING.md) and the workflows for the tagged revision. The source ZIP, source TAR.GZ, Compose bundle and standalone Linux frontend are distributed with SHA-256 checksums.

## v0.1.0

Initial FailureLens AI prerelease maintained by Brajesh Kumar. It includes the Python FastAPI and Next.js prototype, LangGraph orchestration, four synthetic replay scenarios, the source-linked dashboard, printable reports and conversation tooling.

The release adds project branding, static Pages metadata, developer and research documentation, CI, container smoke checks, and versioned distribution archives with SHA-256 sums. Provider credentials and browser microphone permissions are needed for an end-to-end voice demonstration. The API is intended for trusted local use and lacks production tenant isolation and migrations.

See the [validation matrix](TESTING.md) and workflow results for the tagged commit. This preview uses synthetic examples for deterministic demonstrations.
