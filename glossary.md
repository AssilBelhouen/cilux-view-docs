# Glossary and evidence vocabulary

Status: specification; no application runtime has been implemented.

**Desired:** authored draft manifests. **Git:** manifests at a selected immutable commit. **Live:** Kubernetes objects at an observed resource version. **Configured policy:** rule-derived permission for a specific snapshot and context. **Observed traffic:** events actually reported by Hubble.
**Plan:** immutable proposed change plus validation evidence and relevant input hashes. **Release:** correlation of plan/PR/commit with Flux revision and observed readiness. **Snapshot:** bounded observation of topology, policy and capabilities. **Gap:** a time/node/source interval with incomplete collection.
**Allowed:** the supported configured policy permits the supplied context; it does not guarantee routing or application health. **Denied:** supported rules establish a policy refusal. **Conditional:** request attributes, DNS state or another necessary runtime condition is missing. **Unknown:** missing/stale/unsupported evidence prevents a decision.
**Flow event:** one Hubble observation, not necessarily a unique connection or request. **Evidence:** object UID/version, Git SHA, reported policy reference, source node and timestamp, not a guessed explanation.
