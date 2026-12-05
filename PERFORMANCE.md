# Performance

Next.js builds a standalone frontend; the browser loads research artifacts through several API calls. Live latency combines provider requests, financial computation, persistence and graph revisions. The two branches after collection can run in parallel. The fallback poller can increase request volume when WebSocket upgrades fail.

Measure local replay separately from live research. Record the case, machine, commit, container state and provider availability. Use browser timing and server logs to distinguish navigation performance, evidence fetch delays, first progress update and time to terminal state. Inspect response sizes before adding fields to research artifacts.

Bound concurrency and provider budget independently of UI responsiveness. Keep context limits in [Settings](api/app/config.py), use provider quotas, and retry conservatively. Use read-only mounts for fixtures and knowledge. Use [Operations](OPERATIONS.md) for monitoring and [Testing](TESTING.md) for reproducible scenarios.
