# Troubleshooting by evidence layer

Status: specification; no application runtime has been implemented.

| Symptom | Inspect first | What not to infer | Recovery specification |
| --- | --- | --- | --- |
| No traffic rows | Relay coverage, collection window, filters and gaps | No events does not mean denied or idle | Reconnect with bounded replay and show incomplete intervals |
| Configured allow but drops | Both directions, realized policy evidence, drop reason and timestamp | All drops are not policy drops | Compare supported rule explanation to reported verdict; retain mismatch evidence |
| HTTP detail unavailable | Proxy visibility and TLS boundaries | Encrypted payload content cannot be guessed | Show unavailable L7; do not enable interception automatically |
| DNS policy fails | Trusted resolver selection, DNS proxy, FQDN cache conditions and DNS search suffix | A matching hostname alone does not authorize an IP | Explain conditional state and propose reviewed rule changes |
| PR merged, app unhealthy | Flux applied revision, conditions, owned resources and ready endpoints | Merge is not deployment success | Display reconciling/failed and propose a rollback PR |
| Wrong historical workload | Pod UID, owner and time-valid IP association | Current Pod IP mapping is not historical identity | Use the observation-time snapshot; show unresolved when absent |
| Flow store down | Collector spool/queue limit, rejected batches and health | Silence is not complete history | Mark gaps and resume bounded replay; preserve transactional operations |
