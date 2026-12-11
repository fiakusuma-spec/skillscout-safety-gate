# Repository Map

| Path | Purpose | Audience |
|---|---|---|
| `skillscout-safety-gate/` | Runtime skill and references | Users and platform maintainers |
| `adapters/` | Platform-specific packaging guidance | Users and maintainers |
| `governance/` | Reference engine, validators, scorer, fixture generator, release gate | Maintainers and auditors |
| `tests/fixtures/` | Synthetic input cases | Maintainers and auditors |
| `tests/oracles/` | Expected structured outputs | Maintainers and auditors |
| `tests/records/` | Runtime record format and evidence | Test operators |
| `tests/shadow-runs/` | Authoring-time shadow-run records | Maintainers and auditors |
| `docs/` | Product, architecture, security, research, release, maintenance docs | All readers |
| `.github/workflows/` | CI and release workflows | Maintainers |
| `AGENTS.md` | Repository-wide AI agent constraints | Agents and maintainers |
| `.github/copilot-instructions.md` | Copilot-specific guardrails | GitHub Copilot |
| `CITATION.cff`, `AUTHORS.md`, `LICENSE`, `NOTICE` | Citation, attribution, and licensing | Users and researchers |

Keep current source, reproducible tests, versioned decisions, and concise evidence in the repository. Preserve large historical audit handoffs and personal working notes separately unless explicitly selected for publication. Never commit credentials, private account data, temporary downloads, local caches, or unlicensed candidate artefacts.
