# Explain Service ports and configured permissions

Status: specification; no runtime implementation or infrastructure execution.

## Illustrative question: may frontend call API?

Use the [deploy sample](https://github.com/AssilBelhouen/cilux-view-deploy/tree/main/examples/gitops/clusters/lab/apps/demo) as a document exercise. It declares a Service on port 8080, targeting the named container port http on port 80. The Cilium policy therefore evaluates destination endpoint port 80. No request or installation is executed here.

| Step | Evidence to inspect | Expected example conclusion |
| --- | --- | --- |
| Identify destination | Service selector and EndpointSlices at a snapshot | Which API Pod UIDs are selected |
| Resolve port | Service port→targetPort→container port | 8080 front door, 80 endpoint |
| Inspect source egress | Selecting NP/CNP/CCNP and enforcement mode | Separate egress result |
| Inspect target ingress | Selecting rules and matching frontend labels | Separate ingress result on TCP/80 |
| Add HTTP context | Supported proxy plus GET and / path | Conditional if needed context is missing |
| Combine | Both direction results and limitations | Deny if a decisive supported deny matches |

The frontend source is an illustrative existing client, not a resource created by the sample. An HTTP allow does not prove routing, application readiness or successful encrypted HTTP inspection. Broader selecting L4 rules may bypass a narrower HTTP rule and must appear in the explanation.

If a named target port is ambiguous or EndpointSlices are unavailable, show unknown. Do not substitute Service 8080 into a Pod policy query. The final response links exact selecting object versions, timestamps and unresolved assumptions; it is a configured-policy explanation, not a traffic observation.
