# Contributing

This repository contains preparation artifacts. Describe proposed behavior as a specification, never as a shipped feature.
Open an issue before changing an architectural decision or a cross-repository contract. Use a focused `codex/<topic>` branch and a pull request that links the affected specifications and acceptance scenarios.
Use current commit dates, meaningful changes and a DCO sign-off (`git commit --signoff`). No invented test results or contribution-history reconstruction belongs in this project.

Run `python -m pip install -r tools/requirements.txt` and `python tools/validate.py` before submitting. These commands check static artifacts only and do not access a cluster. The same checks run in GitHub Actions.
Include sources, assumptions, failure cases and migration implications. Preserve unknown Kubernetes fields; never commit credentials, kubeconfigs, private keys, real flow captures or customer payloads.

Cross-repository changes identify the normative owner, contract version and consumer update order. A feature is implemented only when its runtime acceptance tests and documentation pass together.
See [project conventions](https://github.com/AssilBelhouen/cilux-view-meta/blob/main/docs/conventions.md).
