# Privacy and data handling

A local research run stores company metadata, sources, excerpts, derived results and report material in SQLAlchemy tables. Conversations and assistant text are associated with research runs. Operators control database volumes and backups. The prototype does not impose automated retention or tenant-specific access policies.

| Data | Handling |
| --- | --- |
| Public company identifiers and evidence | Retrieved by configured providers or loaded from synthetic fixtures and stored with the run |
| Questions and replies | Stored with conversation metadata and citation references |
| Raw voice | Browser produces WAV and server forwards validated audio to the configured transcription provider |
| Speech | The provider receives approved reply text for synthesis |
| Provider inputs | May include selected evidence and user question context |
| Logs | Development logs and errors may disclose identifiers or context. Sanitize before sharing. |
| Pages | Publishes static project content. Host and network logs are governed by the hosting provider. |

Permission to use a microphone comes from the browser. Prefer synthetic inputs when demonstrating voice. The application's recording handling does not control third-party retention of requests. Check the provider account's retention and privacy terms before live use. Keep transcript exports and backups private. For a local deletion request, stop writes first, identify the relevant data stores and backups, and apply the operator's retention policy with suitable authorization. [Data model](DATA_MODEL.md) · [Security](SECURITY.md)
