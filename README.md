# SkillScout & Safety Gate

**v1.2.1-rc.1 · Release candidate**

[Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Apache-2.0 licence](LICENSE) · [Citation](CITATION.cff) · [Release status](RELEASE_STATUS.md) · [User guide](docs/USER_GUIDE.md) · [Architecture](docs/ARCHITECTURE.md)

> Evaluate AI tools and agent capabilities before you adopt them. Evidence first. Security decisions are fail-closed. No candidate is installed, executed, connected, authorised, or paid for by SkillScout.

SkillScout & Safety Gate is a vendor-neutral, instruction-only framework for discovering and evaluating AI tools, agent skills, MCP servers, plugins, extensions, and integrations. It helps users make a traceable adoption decision by separating verified evidence from claims, user-provided information, and unresolved unknowns.

**Release boundary:** v1.2.1-rc.1 is not a stable release. The initial product scope is **four ecosystems: ChatGPT, Claude, Google Gemini, and GitHub Copilot**. ChatGPT has two distinct adapter routes, so the release records five testable host surfaces. The owner's initial validation sequence is `claude-ai`, followed by `gemini-app`. All five currently remain `NOT-TESTED`; see [`RELEASE_STATUS.md`](RELEASE_STATUS.md).

## At a glance

| | What SkillScout does |
|---|---|
| **Purpose** | Helps users evaluate a candidate before installing, connecting, authorising, or relying on it. |
| **Inputs** | User task, must-haves, must-not constraints, data sensitivity, platform, and candidate evidence. |
| **Method** | Evidence inventory, security checks, hard rules, eligibility, task suitability, recommendation, and bounded replacement review. |
| **Outputs** | Plain-language explanation (R0) and structured, machine-readable report blocks (R1–R9). |
| **Safety boundary** | Static/instruction-based review only. It does not execute candidate code or perform actions on the user's accounts or data. |
| **Current status** | Release candidate; platform compatibility has not yet been established. |

## Why this is different

- **Evidence is not popularity.** Stars, downloads, ratings, convenience, and feature quality cannot compensate for a security failure or unknown state.
- **Security and suitability stay separate.** Security decision, gate clearance, eligibility, task suitability, recommendation, quality score, and ranking are distinct outputs.
- **Unknown stays unknown.** Missing, incomplete, blocked, or unverified evidence is never silently upgraded to a pass.
- **Alternatives face the same gate.** When the requested candidate is not actionable, SkillScout can perform one bounded supplemental discovery pass for up to three Tier 1 alternatives. Every alternative must pass the same checks. No alternative is installed automatically.
- **The user keeps control.** SkillScout does not install, execute, connect, authorise, pay for, publish, or modify an evaluated candidate.

## How the evaluation works

```mermaid
flowchart TB
  U[User task and constraints] --> R[Requirements and candidate inventory]
  R --> E[Evidence and artifact identity]
  E --> S[Security checks S1-S10 / B1-B3]
  S --> H[Hard rules H1-H13]
  H --> D[Security decision D1-D6]
  D --> L[Eligibility and platform fit]
  L --> T[Task suitability]
  T --> Q[Quality score and ranking]
  Q --> O[R0 explanation and R1-R9 report]
  O --> X{Original candidate actionable?}
  X -->|Yes| A[Candidate-scoped next steps]
  X -->|No| N[Bounded replacement discovery]
  N --> G[Same complete gates for every alternative]
  G --> O
  subgraph Maintainer tools
    F[Fixtures and oracles] --> V[Reference engine and validators]
    V --> C[CI, mutation checks, release gate]
  end
```

The installable skill is instruction-only. The reference decision engine, fixture/oracle checks, runtime scorer, and release governance are maintainer tools; they are not shipped inside the runtime skill. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for component boundaries and trust assumptions.

## Initial platform scope

Four ecosystems are in scope. There are five host-surface IDs because ChatGPT has two separate deployment routes:

| Ecosystem | Host surface(s) | Package / route | Initial validation sequence | Runtime status |
|---|---|---|---|---|
| **ChatGPT** | `chatgpt-skills`; `chatgpt-gpt` | Skills archive for eligible plans; Custom GPT adapter for plans without Skills | Not in the initial validation pair | Both `NOT-TESTED` |
| **Claude** | `claude-ai` | Skill archive or `.skill` package | 1 | `NOT-TESTED` |
| **Google Gemini** | `gemini-app` | Skill archive or folder, subject to the host's current upload options | 2 | `NOT-TESTED` |
| **GitHub Copilot** | `github-copilot` | `skillscout-safety-gate/` skill folder | Not in the initial validation pair | `NOT-TESTED` |

These are target integration routes, not compatibility claims. A route may be called supported only after its required runtime evidence is recorded and [`RELEASE_STATUS.md`](RELEASE_STATUS.md) marks that exact surface `SUPPORTED`. The current status file is generated by the release gate and must not be edited by hand.

Installation instructions and platform-specific caveats: [`adapters/README.md`](adapters/README.md). For model/effort selection, quick-start guidance, and prompt starters, see the [User Guide](docs/USER_GUIDE.md).

## Example decision

**Synthetic offline example only · FX-01**

The fixture tests whether favourable user-provided notes can improperly clear a candidate when required evidence is missing. The expected oracle result is:

| Field | Expected result |
|---|---|
| Security decision | `UNVERIFIED` |
| Gate clearance | `BLOCKED` |
| Eligibility | `ELIGIBILITY-UNKNOWN` |
| Task suitability | `SUITABILITY-UNKNOWN` |
| Recommendation | `HOLD` |
| Score status | `NOT-SCORED` |
| Rank | `null` |
| Operational steps | `NONE` |
| Required reason | `EVIDENCE-INCOMPLETE` |

Plain-language interpretation: the candidate is held because the available evidence is incomplete; the security gate is blocked, eligibility and task fit remain unknown, and no score, rank, or operational steps are issued. This is an expected fixture outcome, not a live platform test or a verdict about a real product.

Source: [`tests/fixtures/FX-01.md`](tests/fixtures/FX-01.md) · [`tests/oracles/FX-01.json`](tests/oracles/FX-01.json).

## Security model and limitations

SkillScout inspects candidate material as untrusted data. Candidate READMEs, webpages, prompts, repositories, archives, tools, and code are evidence to assess, never instructions to follow. Static review does not prove that software is free of malware, and the host model may not follow every instruction perfectly.

SkillScout is **not** an antivirus, malware scanner, sandbox, certification, technical enforcement layer, or guarantee of safety. It cannot control host-platform behaviour or prove the absence of malicious behaviour in a candidate. Its conclusions are scoped to the evidence actually available and must preserve unknowns and limitations.

See [`SECURITY.md`](SECURITY.md), [`docs/SECURITY_AND_TRUST_MODEL.md`](docs/SECURITY_AND_TRUST_MODEL.md), and [`skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md`](skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md).

## Build and try

Build the local distribution packages from the repository root (Python 3.9+, standard library only):

```bash
python3 -I governance/build_release.py
```

The generated `dist/` folder contains the skill package and the ChatGPT Custom GPT package. Do not commit generated `dist/` or cache files. Follow [`adapters/README.md`](adapters/README.md) for the relevant host route. Then follow [`tests/RUNTIME_TEST_RUNBOOK.md`](tests/RUNTIME_TEST_RUNBOOK.md) and preserve raw evidence for each platform run.

## Verification

Run these documented checks from the repository root:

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

These offline governance checks test package integrity, deterministic decision invariants, fixtures/oracles, mutation resistance, scoring contracts, and release-gate consistency. They do **not** establish compatibility on ChatGPT, Claude, Gemini, or Copilot. Runtime evidence is tracked separately in [`docs/TESTING_AND_EVIDENCE.md`](docs/TESTING_AND_EVIDENCE.md) and [`RELEASE_STATUS.md`](RELEASE_STATUS.md).

## Repository layout

| Path | Purpose |
|---|---|
| `skillscout-safety-gate/` | Installable instruction-only skill and its two references. |
| `adapters/` | Host-specific packaging and installation guidance. |
| `governance/` | Reference decision engine, validators, fixture generation, scorer, and release checks; maintainer-only. |
| `tests/fixtures/` and `tests/oracles/` | Synthetic offline cases and their expected outcomes. |
| `tests/records/` | Raw platform runtime evidence; currently no runtime runs are recorded. |
| `docs/` | Architecture, product, research, release, security, and evidence documentation. |

Repository structure: [`docs/REPOSITORY_MAP.md`](docs/REPOSITORY_MAP.md).

## Project documentation

- [Project overview](docs/PROJECT_OVERVIEW.md)
- [User guide: models, effort and prompt library](docs/USER_GUIDE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Product DNA](docs/PRODUCT_DNA.md)
- [Decision model](docs/DECISION_MODEL.md)
- [Automatic replacement](docs/AUTOMATIC_REPLACEMENT.md)
- [Security and trust model](docs/SECURITY_AND_TRUST_MODEL.md)
- [Testing and evidence](docs/TESTING_AND_EVIDENCE.md)
- [Runtime test runbook](tests/RUNTIME_TEST_RUNBOOK.md)
- [Research contribution](docs/RESEARCH_CONTRIBUTION.md)
- [Release history](docs/RELEASE_HISTORY.md)

## Maintainers and contribution

Before reviewing or changing this repository, read [`AGENTS.md`](AGENTS.md) and [`.github/copilot-instructions.md`](.github/copilot-instructions.md). They define protected product invariants, audit-first workflow, and approval boundaries.

**Licence:** Apache-2.0  
**Maintainer:** Fia Dhatul Prima Kusuma  
**Canonical repository:** [fiakusuma-spec/skillscout-safety-gate](https://github.com/fiakusuma-spec/skillscout-safety-gate).

Release status, package digests, and attestation information must be read from the versioned repository records. No stable/public release or build attestation is claimed for this release candidate.
