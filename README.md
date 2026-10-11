# Cilux View — docs

Architecture, guides, glossary and operational documentation.

**Preparation only:** original research, specifications, illustrative examples and static checks. There is no Cilux View application binary, running UI, deployed collector or live-tested cluster integration in this repository. Prepared on October 11, 2026, using actual commit dates.

Cilux View will let users design Kubernetes applications, propose changes through reviewed Flux GitOps, explain configured Cilium policy, and compare it with observed Hubble traffic. Target: self-hosted, one cluster, DNS/HTTP authoring and 24-hour flow history.

## Project repositories

- [meta](https://github.com/AssilBelhouen/cilux-view-meta) — Contribution rules, coding conventions and project maintenance
- [community](https://github.com/AssilBelhouen/cilux-view-community) — Product requirements, research, ADRs and the ordered roadmap
- [core](https://github.com/AssilBelhouen/cilux-view-core) — Backend, topology, policy, collector and API specifications
- [ui](https://github.com/AssilBelhouen/cilux-view-ui) — Visual deployment and network experience specifications
- [cli](https://github.com/AssilBelhouen/cilux-view-cli) — Development and platform command specifications
- [docs](https://github.com/AssilBelhouen/cilux-view-docs) — Architecture, guides, glossary and operational documentation
- [deploy](https://github.com/AssilBelhouen/cilux-view-deploy) — Packaging, access, Flux delivery and release specifications

## Static validation

```bash
python -m pip install -r tools/requirements.txt
python tools/validate.py
```

See [validation scope](VALIDATION.md), [contributing](CONTRIBUTING.md), [security reporting](SECURITY.md), [license](LICENSE) and [attribution](NOTICE).

## Reading path

- [architecture.md](architecture.md)
- [documentation-site.md](documentation-site.md)
- [glossary.md](glossary.md)
- [onboarding.md](onboarding.md)
- [operations.md](operations.md)
- [troubleshooting.md](troubleshooting.md)
