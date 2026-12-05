# Next.js dashboard

[App Router layout](../web/app/layout.tsx) owns metadata, the global stylesheet and maintainer links. [The dashboard](../web/app/page.tsx) owns view and selected evidence state. [The API client](../web/lib/api.ts) converts research API responses into UI types and provides bundled demo fallback. [AssistantPanel](../web/components/AssistantPanel.tsx) owns chat turns, browser recording, transcription and playback.

| View or component | Use |
| --- | --- |
| Overview | Status, evidence-backed outcome, chart, turning points and chronology |
| Failure analysis | Verification, competing explanations, case patterns and assistant |
| Final report | Printable report for the selected run |
| EvidenceDrawer | Resolve source records in run context and display text, URL and errors |
| ProgressRail | Map node states to the research pipeline |

```mermaid
flowchart LR
  Search --> APIClient["API client"]
  APIClient --> Backend
  APIClient --> Bundle["Bundled replay"]
  Backend --> State["Research run state"]
  Bundle --> State
  State --> Views
  Views --> Drawer["Evidence drawer"]
  Views --> Report["Printable report"]
```

The client starts a run by posting company ID and optional CIK. A response containing a run ID becomes a neutral pending shell. Wait for status or fallback polling before treating report panels as available. An unavailable backend may trigger local replay behavior for supported selections. Confirm which mode is visible before taking a screenshot.

Voice capture depends on a supported browser, microphone access and local/HTTPS context. The panel processes audio for WAV transcription, while text remains available independently. Test evidence interactions using keyboard controls and inspect responsive presentation under [Accessibility](../ACCESSIBILITY.md).
