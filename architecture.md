# System architecture

Status: specification; no application runtime has been implemented.

## Intended data flow

```mermaid
flowchart LR
  UI[Visual UI] --> API[Core API]
  CLI[cilux CLI] --> API
  API --> PG[(PostgreSQL)]
  API --> K[Kubernetes read and validation]
  API --> GH[Reviewed GitOps PR]
  GH --> F[Flux]
  F --> K
  H[Hubble Relay] --> C[Collector]
  K --> C
  C --> CH[(ClickHouse: 24h)]
  CH --> API
```

Runtime UI and API are separate services; the collector is a separate process from the same core codebase. UI uses the versioned REST contract and authenticated SSE. Hubble gRPC stays inside the cluster and is never directly exposed to the browser.
Kubernetes and Flux watchers supply live state. Core stores immutable authored revisions/plans and release correlation in PostgreSQL. Collector supplies redacted flow metadata and collection gaps to ClickHouse. Observed events carry snapshot references; current policies never silently rewrite historical explanations.
Flux is the sole apply owner for configured GitOps paths. A GitHub App may create scoped PRs; it may not auto-merge, change workflows, administer repositories or grant itself permissions. Operators install the app and provide secrets outside these repositories in a later phase.
The authoritative design lives in [community ADRs](https://github.com/AssilBelhouen/cilux-view-community/tree/main/adr), [core contracts](https://github.com/AssilBelhouen/cilux-view-core/tree/main/contracts) and [deployment specifications](https://github.com/AssilBelhouen/cilux-view-deploy).
