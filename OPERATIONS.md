# Operations and recovery

## Startup and health

Start the stack in replay unless a live run is explicitly required. Inspect `docker compose ps`, `/healthz` and one completed replay result. Track error rate, process restarts, provider timeouts, workload latency and database space. The prototype writes development process output and run-level errors. It includes no managed monitoring service.

## Backup

For PostgreSQL, schedule a `pg_dump` using authorized database credentials and record the application commit and PostgreSQL version. For SQLite, use its backup facilities or stop writes before copying the file. Protect run records, transcripts and evidence exports as private data. Verify checksums and protect backups with restricted access.

## Recovery

Restore to an isolated database first. Start with matching application and schema versions, confirm counts for runs and conversation messages, dereference sample evidence and run a synthetic test. Point the application at the restored database only after checks pass. Keep the old data until rollback is no longer needed. Replay fixtures are tracked sources and should be restored from the matching commit.

## Shutdown and incidents

Stop foreground processes cleanly or run `docker compose down`. Document unfinished runs and treat them as incomplete after process shutdown. API background tasks are process-local. Restart the run only after checking downstream budget and avoiding duplicate requests. [Security response](SECURITY.md) · [Troubleshooting](TROUBLESHOOTING.md)
