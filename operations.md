# Operational requirements

Status: specification; no application runtime has been implemented.

Monitor API readiness, informer freshness, collector TLS/peer coverage, ingestion lag, queue occupancy, lost/rejected events, ClickHouse TTL/disk pressure and Flux reconciliation. Health is component-specific; an API answering healthz is not proof that policies or telemetry are fresh.
PostgreSQL backups preserve drafts, immutable plans, release correlation, authorization and audit history. ClickHouse history is deliberately short-lived and should not be copied into unlimited backups. Restore tests must demonstrate role/scoping correctness and stale-snapshot labeling.
Serve user traffic through TLS and OIDC. Validate Hubble server names and CA chains; require client authentication for the selected Relay configuration. Do not reuse a kubeconfig in the browser or mount the Docker socket.
Queryable history is 24 hours at request time; physical removal can lag asynchronous TTL processing. Alert on sustained expiry lag and disk pressure, and document removal intervals. Default exports also respect the same horizon and authorization.
Upgrades require actual component/schema compatibility and rollback notes. Schema changes in the event store and transactional DB follow independent versioning; no runtime upgrades are performed during preparation.
