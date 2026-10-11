# Future operator onboarding

Status: specification; no application runtime has been implemented.

These are prerequisites for a future implementation, not commands that install Cilux today.

| Step | Target and purpose | Prerequisite | Expected example | Failure handling |
| --- | --- | --- | --- | --- |
| Inventory APIs | Operator client; establish capabilities | Existing Kubernetes and Cilium | Kubernetes version, served policy CRDs and Flux APIs found | Missing APIs disable dependent features rather than auto-installing operators |
| Verify Hubble | Operator/client and collector identity; obtain flow evidence | Relay and valid TLS trust | Node coverage and authenticated connection shown | Invalid trust, missing peers or RBAC appear as unavailable/gap states |
| Select namespaces | Platform administrator; bound data access | OIDC and scoped roles | One allowlisted application namespace | Denied namespaces must not leak through topology, flows or export |
| Select GitOps target | Administrator; define ownership | GitHub App and Flux source | Allowed repository/branch/path and matching Flux source | Block path escape, conflicting writers and stale plans |
| Provision stores | Operator; persist drafts and 24h metadata | PostgreSQL and ClickHouse/PVC sizing | Ready transactional and telemetry stores | Flow-store outage marks coverage gaps; it must not corrupt draft state |
| First delivery | Editor; review and deploy a draft | Supported namespace and image refs | PR, merged SHA, applied Flux revision and resource readiness | A merged PR stays reconciling/failed until actual evidence arrives |

Later installation instructions must pin actual released artifacts and include purpose, target, prerequisites, commands, example results and failure cases. No placeholder image digest is treated as installable.
