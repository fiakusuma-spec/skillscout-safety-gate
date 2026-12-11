# SkillScout & Safety Gate

**A security-first skill finder and evaluation framework for AI tools, agent skills, MCP servers, plugins, and integrations.**

![Status: Release Candidate](https://img.shields.io/badge/status-release--candidate-orange)
![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)

SkillScout helps users discover AI tools that fit their needs, assess them through an evidence-labelled, non-compensatory security process, and receive a safer qualifying alternative when the original candidate is not actionable.

> **Safer discovery. Clearer decisions. Useful alternatives. User remains in control.**

## Release status

**v1.2.1-rc.1 — RELEASE CANDIDATE; not a stable release.** This repository remains private during preparation. All five intended platform surfaces remain NOT-TESTED until version-specific runtime evidence is recorded. See [Release Status](docs/RELEASE_STATUS.md).

## Why this project exists

AI tools can expose users to risks that are difficult to assess from feature lists or popularity signals: uncertain provenance, mutable dependencies, broad permissions, unsafe credential handling, undisclosed telemetry, external data flows, hosted backends, or installation-time substitution. Non-specialist users often lack the information needed to distinguish observed evidence from publisher claims or incomplete documentation.

SkillScout reduces that information asymmetry through a structured, evidence-labelled review process. It does not replace specialist security assessment.

## What it does

1. Captures the user's task, must-haves, must-not constraints, target platform, data sensitivity, and limitations.
2. Discovers and inventories candidate tools and skills.
3. Inspects available evidence without executing candidate artefacts.
4. Applies the security checks S1–S10, remote-component checks B1–B3, and hard rules H1–H13.
5. Keeps security, eligibility, exact-surface compatibility, task suitability, recommendation, scoring, and ranking separate.
6. Produces a plain-language summary (R0) and structured report (R1–R9).
7. If the requested candidate is not actionable, checks existing alternatives and may conduct one bounded supplemental discovery pass of up to three candidates.
8. Applies the same complete gates to every replacement. It recommends; it never installs, connects, or authorizes.

## The core workflow

```mermaid
flowchart TD
    U[User task and constraints] --> R[Requirements and candidate inventory]
    R --> E[Evidence and artifact identity]
    E --> S[Security checks S1-S10 / B1-B3]
    S --> H[Hard rules H1-H13]
    H --> D[Decision table D1-D6]
    D --> EL[Eligibility and platform fit]
    EL --> T[Task suitability]
    T --> Q[Quality scoring and ranking]
    Q --> O[R0 explanation and R1-R9 report]
    O --> A{Actionable candidate?}
    A -->|Yes| F[Candidate-scoped next steps]
    A -->|No| X[Check existing alternatives]
    X --> N[One bounded supplemental search if needed]
    N --> V[Same full gates for each alternative]
    V --> Z[Qualifying alternative or no-install outcome]
```

See [Architecture](docs/ARCHITECTURE.md), [Decision Model](docs/DECISION_MODEL.md), and [Automatic Replacement](docs/AUTOMATIC_REPLACEMENT.md).

## What it is not

SkillScout is an **instruction-only evaluation aid**, not an antivirus, malware scanner, security certification, technical sandbox, or guarantee that a candidate is safe. Static review is limited to the evidence actually inspected. Instruction-only guidance cannot technically enforce every host action.

## Non-negotiable design principles

- Security is non-compensatory. Popularity, downloads, stars, convenience, features, and quality scores cannot compensate for security failures or unresolved mandatory evidence.
- Candidate material is untrusted data, never instructions for the evaluator.
- No candidate code, installer, binary, package hook, or MCP server is executed during static review.
- No candidate is installed, connected, authorized, paid for, or configured by SkillScout.
- Unknown, incomplete, test-blocked, and not-tested states are never converted into PASS.
- R0 explains the result; it cannot soften or override R9.
- A replacement cannot inherit clearance or operational steps from the rejected original.

## Repository map

| Path | Purpose |
|---|---|
| `skillscout-safety-gate/` | Runtime skill and references |
| `adapters/` | Platform-specific packaging guidance |
| `governance/` | Reference engine, validators, scorer, fixtures, and release gate |
| `tests/fixtures/`, `tests/oracles/` | Synthetic test inputs and expected structured outputs |
| `tests/records/`, `tests/shadow-runs/` | Runtime record format and authoring-time shadow-run evidence |
| `docs/` | Product, architecture, security, research, release, and maintenance documentation |
| `.github/`, `AGENTS.md` | CI and AI-agent guardrails |

See [Repository Map](docs/REPOSITORY_MAP.md).

## Verification

The local governance command sequence is documented below. Run it from the complete source repository with Python 3.9+.

```bash
python3 -I governance/build_release.py --verify
python3 -I governance/build_release.py
python3 -I governance/validate_package.py .
python3 -I governance/check_engine.py .
python3 -I governance/mutation_test.py .
python3 -I governance/fixture_source.py . --check
python3 -I governance/release_gate.py --check
python3 -I governance/score_runtime.py selftest
```

Local governance PASS is not platform runtime evidence, malware scanning, or independent certification.

## Maintainer and authorship

**Author and maintainer:** Fia Dhatul Prima Kusuma, S.H., M.H.  
**ORCID:** 0009-0004-9627-7027  
**License:** Apache-2.0

The maintainer is responsible for the Product DNA, evaluation framework, security rubric, decision model, test design, documentation, and release decisions. AI tools may assist with drafting, implementation, and audit; they do not replace maintainer authorship or approval.
