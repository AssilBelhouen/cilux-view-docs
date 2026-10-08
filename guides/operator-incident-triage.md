# Define operator triage by component boundary

Status: specification; no runtime implementation or infrastructure execution.

## Preserve evidence and choose the responsible boundary

Begin with the affected namespace, query window, snapshot/release ID and source freshness. Use identifiers and redacted counters in an incident record; do not attach kubeconfigs, tokens, raw HTTP requests or unrestricted cross-namespace dumps.

| Symptom | First boundary to inspect | Required user-visible state |
| --- | --- | --- |
| UI loads but topology fails | API authorization and Kubernetes read discovery | Denied/unavailable with source timestamp |
| Drafts work but flows fail | Collector, Relay coverage and ClickHouse | Telemetry degraded; drafts remain distinct |
| PR merged but rollout failed | Flux applied revision, conditions and resource health | Failed/reconciling, not deployed |
| Flow names look incorrect | Historical UID/IP association | Unknown until time-valid evidence exists |
| Retention disk pressure | Logical query bounds, TTL lag and queue pressure | Coverage gaps and storage warning |
| Explanation lacks HTTP details | Proxy capabilities and encrypted-traffic boundary | Conditional L7 result |

Record what was observed before restarting a component. Reconnection may recover only the bounded replay buffer, so retain the outage interval. Restore and rollback are separate operations: Git can revert a manifest without restoring stateful data.

The escalation record names a component owner, exact versions/revisions, safe evidence links and unexecuted assumptions. Avoid retry loops that widen permissions or silently disable validation. This playbook is proposed operational behavior; it contains no live diagnostic commands or incident evidence from a deployed Cilux system.
