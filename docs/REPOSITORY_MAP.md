# Repository map

This repository separates the user-facing skill, reference governance material, maintainer tooling, tests, and project evidence.

| Path | Purpose | Intended audience |
|---|---|---|
| `skillscout-safety-gate/` | Installable instruction-only skill and its references | End users and platform adapters |
| `adapters/` | Host-specific packaging and installation guidance | End users and maintainers |
| `governance/` | Deterministic reference engine, validators, scorers, fixture generation, and release checks | Maintainers and auditors |
| `tests/fixtures/` | Synthetic input cases | Maintainers and auditors |
| `tests/oracles/` | Expected structured outcomes for fixtures | Maintainers and auditors |
| `tests/records/` | Runtime evidence records and their format | Test operators |
| `tests/shadow-runs/` | Authoring-time shadow-run records; not platform compatibility evidence | Maintainers and auditors |
| `tests/ACCEPTANCE_TESTS.md` | Acceptance criteria | Maintainers and auditors |
| `tests/RUNTIME_TEST_RUNBOOK.md` | Instructions for platform runtime testing | Test operators |
| `tests/REPLACEMENT_TEST_PLAN.md` | Networked replacement discovery test plan | Test operators |
| `docs/USER_GUIDE.md` | Quick start, model/effort guidance, and prompt library | End users |
| `docs/MODEL_EFFORT_EVIDENCE.md` | Dated, test-specific model/effort observations and update rules | Test operators and maintainers |
| `docs/` | Product, research, release, security, and evidence documentation | All readers |
| `.github/workflows/` | CI and release workflow definitions | Maintainers |
| `.github/copilot-instructions.md`, `AGENTS.md` | Guardrails for AI coding agents | AI coding agents and maintainers |
| `AMENDMENT_REGISTER_*.md`, `OWNER_DECISIONS.md` | Version-specific changes and maintainer decisions | Maintainers and auditors |
| `FILE_HASHES_SHA256.txt`, `RELEASE_DIGESTS.txt` | Integrity and reproducible-build records | Maintainers and auditors |

## What belongs in this repository
Keep current source, reproducible tests, versioned decisions, release evidence, and concise project documentation. Preserve historical bundles and raw external audit handoffs in a separate private archive unless a maintainer explicitly decides they are appropriate for publication.

## What does not belong here
Do not commit credentials, local environment files, private account data, unredacted personal information, unlicensed third-party materials, temporary downloads, or generated Python caches. Do not represent draft or untested material as a stable release.
