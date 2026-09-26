# Read permissions and traffic without conflating them

Status: specification; no runtime implementation or infrastructure execution.

## Five layers answer different questions

Desired drafts explain intent. A Git revision explains what review merged. Live resources explain the cluster's current objects. Configured policy explains supported permission rules at a snapshot. Hubble observations explain what selected observation points reported during a time window.

| Apparent contradiction | Investigation | Safe interpretation |
| --- | --- | --- |
| Allowed policy but no observed events | Coverage, time/filter selection and whether traffic was generated | Permission is not proof of traffic |
| Denied policy and a FORWARDED observation | Historical rule version, reply/direction, observation point and realized state | Investigate different evidence boundaries |
| DROPPED observation without policy attribution | Upstream drop reason and attribution availability | Do not invent a matching deny rule |
| Several observations for one five-tuple | Nodes/points, replies and reconnect duplicates | Event count is not connection count |
| Pod name matches but UID differs | Temporal identity and IP reuse | Different workload instance |
| A healthy stream contains gaps | Relay node status, loss and store pressure | Connection health is not complete coverage |

An illustrative screen should show snapshot ID, source reference, observedAt and ingestion time where relevant. A current policy must not overwrite the historical explanation of an old event. DNS and HTTP-dependent answers may remain conditional even when L4 peers resolve.

Queries are limited to the 24-hour logical horizon and authorized namespaces. The interface displays the effective window and gaps alongside observations. These are reading rules for the planned platform; the current examples are fabricated and no real traffic has been collected.
