# Validation scope and evidence

Status: specification; no application runtime has been implemented.

Preparation validation parses YAML/JSON, verifies local Markdown links, validates schema references and checks credential-shaped content. Core additionally validates OpenAPI/examples and semantic fixture consistency. Community validates dependency order. Illustrative RBAC is checked to remain read-only and avoid Secret-value access.
See [validator](tools/validate.py) and [pinned requirements](tools/requirements.txt). The [GitHub workflow](.github/workflows/preparation.yml) runs the same checks; a committed workflow is not proof that GitHub has run it. The final project report records actual local/remote outcomes.
Policy fixtures are expected results, not an implemented evaluation engine. Runtime scenarios, Go tests, UI/browser checks, Cilium/Hubble/Flux integrations, retention behavior, TLS/auth, backups and upgrades have not been executed. No infrastructure or installer example was executed.

## Executed local checks — October 11, 2026

Pinned Python 3.12 validators passed: markdown: 11, localLinks: 14, yamlDocuments: 4; runtimeExecuted: false. Cross-repository target/path checks passed.
