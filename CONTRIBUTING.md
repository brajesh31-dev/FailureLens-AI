# Contributing

1. Reproduce the behavior in replay using an existing saved case or a narrow synthetic input.
2. Find the affected route, provider or dashboard state in the [implementation inventory](docs/implementation-status.md).
3. Keep Python execution on the API, TypeScript presentation on the frontend and keys out of client code.
4. For a graph change, document state inputs and outputs, avoid shared keys across parallel branches, preserve bounded revision and keep unsupported claims out of final reports.
5. For metrics, preserve unit, period, disclosed/derived status and evidence provenance. Cover missing and zero values where applicable.
6. Run relevant tests and add a regression where existing coverage would miss a concrete bug. Update the authoritative documentation guide.
7. Commit focused changes with meaningful subjects. Check that no build outputs, transcripts, recordings or credentials are staged.

Operational release and direct-main rules are recorded in [Handoff](PROJECT_HANDOFF.md). Report security issues through the private route described in [Security](SECURITY.md).
