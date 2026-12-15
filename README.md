# SkillScout & Safety Gate

**v1.2.1-rc.1 · Release candidate**

[Install SkillScout](docs/INSTALL_CLAUDE.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Apache-2.0 licence](LICENSE) · [Citation](CITATION.cff) · [Release status](RELEASE_STATUS.md) · [User guide](docs/USER_GUIDE.md) · [Architecture](docs/ARCHITECTURE.md)

> Evaluate AI tools and agent capabilities before you adopt them. Evidence first. The security decision is fail-closed by design. SkillScout's instructions forbid installing, executing, connecting, authorising, or paying for any candidate; they are instructions to the host model, not technical enforcement.

SkillScout & Safety Gate is a vendor-neutral, instruction-only framework for discovering and evaluating AI tools, agent skills, MCP servers, plugins, extensions, and integrations. It helps users make a traceable adoption decision by separating verified evidence from claims, user-provided information, and unresolved unknowns.

In practice it is a set of instructions that you load into an AI assistant (a "skill finder"), not an application, service, or scanner. For the task you describe, it reviews the candidates you name and, where the host provides search or fetch tools, can also look for candidates itself; without those tools it reviews only the material you supply. Only when the requested candidate is not actionable does it run a further search for alternatives, and that is one bounded pass, not an open-ended hunt, and again only if the host provides those tools. It applies the Safety Gate, a fail-closed, non-compensatory security review, before any eligibility, task suitability, recommendation, score, or rank is given. A candidate that cannot be fully reviewed stays blocked. It is meant for researchers, educators, developers, students, and organisations that assess AI tools before adoption; the project does not claim production maturity.

## Install SkillScout (one file, one skill)

**Download the ready-to-upload package:** [SkillScout v1.2.1-rc.1 (ZIP)](https://github.com/fiakusuma-spec/skillscout-safety-gate/raw/refs/heads/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.zip?download=1).

The ZIP already contains `SKILL.md` and both required reference files in the correct `references/` folder. Upload that ZIP once in the host's Skills upload screen. **Do not select the three Markdown files one by one.** The two reference files are part of the same skill; they are not separate skills.

- **Claude:** open [the Claude installation guide](docs/INSTALL_CLAUDE.md). Upload the single skill ZIP from Settings → Plugins → Skills → Find and add more plugins → Upload a plugin.
- **Other platforms:** follow [the platform-specific adapter guide](adapters/README.md).

**Public direct download:** the versioned skill ZIP is stored in this repository under `downloads/`. Anyone can download the ZIP directly using the link above; no GitHub Actions artifact or repository source archive is needed. [SHA-256 checksum](https://raw.githubusercontent.com/fiakusuma-spec/skillscout-safety-gate/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.sha256). This remains a release candidate, not a stable release; host-platform compatibility is still `NOT-TESTED`.

Do not download the repository's source archive as a runtime skill. The source archive contains maintainer tools and documentation that are not part of the installable skill.

## Status

Checked on 2026-12-15. If this table and the generated records differ, [`RELEASE_STATUS.md`](RELEASE_STATUS.md) and [`governance/publication.json`](governance/publication.json) are authoritative.

| Dimension | State |
|---|---|
| **Repository** | **PUBLIC.** Visibility is a repository setting; it is not a product release. |
| **Product** | **RELEASE-CANDIDATE**, v1.2.1-rc.1. Not a stable release. No tag, GitHub Release, or build attestation is recorded. |
| **Host platforms** | Four ecosystems (ChatGPT, Claude, Google Gemini, GitHub Copilot) in five host surfaces. All five are `NOT-TESTED`; no runtime evidence is recorded. |
| **Evidence** | Offline governance checks only. Nothing has been validated on a host platform. See [Evidence status](#evidence-status). |

## At a glance

| | What SkillScout does |
|---|---|
| **Inputs** | User task, must-haves, must-not constraints, data sensitivity, platform, and candidate evidence. |
| **Method** | Evidence inventory, security checks, hard rules, eligibility, task suitability, recommendation, and bounded replacement review. |
| **Outputs** | A plain-language summary (R0), structured report sections (R1–R8, plus A–I for each Tier 1 candidate), and mandatory machine-readable blocks (R9). R0 explains; it cannot change R9. |
| **Safety boundary** | Designed for static, instruction-based review only. Its instructions forbid executing candidate code or acting on the user's accounts or data; it cannot technically enforce this, and host permissions are separate. The user decides on, and performs, any installation or other operation. |

## Design principles

- **Evidence is not popularity.** Stars, downloads, ratings, convenience, and feature quality cannot compensate for a security failure or unknown state.
- **Security and suitability stay separate.** Security decision, gate clearance, eligibility, task suitability, recommendation, quality score, and ranking are distinct outputs.
- **Unknown stays unknown.** Missing, incomplete, blocked, or unverified evidence is never silently upgraded to a pass.
- **Alternatives face the same gate.** When the requested candidate is not actionable, SkillScout can run one bounded discovery pass for up to three Tier 1 alternatives, if the host provides search or fetch tools; otherwise it reports `SEARCH-UNAVAILABLE` and invents no candidate. Every alternative must pass the same checks, and none is installed automatically. Successful networked replacement selection is `NOT-TESTED`.

## How the evaluation works

```mermaid
flowchart TB
  U["R1: task and constraints"] --> I["Discovery and candidate inventory, R2 and R3"]
  I --> P["Security checks S1-S10 and B1-B3, hard rules H1-H13"]
  P --> D["Security decision D1-D6"]
  D --> L["Eligibility E1-E2 and task suitability T1"]
  L --> M["Recommendation"]
  M --> X{"Requested candidate is ADOPT or LIMITED-TRIAL?"}
  X -->|Yes| Q
  X -->|No| K{"Qualifying alternative among inventoried candidates?"}
  K -->|Yes| Q
  K -->|No| S{"Search or fetch tools available?"}
  S -->|No| SU["SEARCH-UNAVAILABLE"]
  S -->|Yes| B["One bounded pass: up to three more candidates, same R1"]
  B --> A["Each alternative passes the same S and B checks, H rules, D1-D6, E, T1 and recommendation"]
  A --> F{"Qualifying alternative found?"}
  F -->|Yes| Q
  F -->|No| NQ["NO-QUALIFYING-ALTERNATIVE and NO-INSTALL"]
  Q["Quality score and ranking, ADOPT and LIMITED-TRIAL only"] --> O
  SU --> O
  NQ --> O
  O["R0 explanation and R1-R9 report, R7 steps only for ADOPT or LIMITED-TRIAL candidates"]
  subgraph Maintainer tools
    FX["Fixtures and oracles"] --> V["Reference engine and validators"]
    V --> C["CI, mutation checks, release gate"]
  end
```

Tier 0 reviews metadata and provenance only; Tier 1 is static inspection of the exact in-scope artifacts, without execution (dynamic Tier 2 testing is outside this version). Tracks B, MIXED, and TRACK-UNKNOWN (hosted or unclassified components) never reach full clearance. S and B are security checks, H are hard rules, D1–D6 is the ordered decision table, R0–R9 are report sections, and Q1–Q9 are the scoring and ranking rules. A *qualifying alternative* is a distinct, independently identified candidate that has passed the same review, is `ADOPT` or `LIMITED-TRIAL`, `ELIGIBLE`, and `SUITABLE` for the exact surface and must-haves, and has an exact reviewed target; a fork or rename does not inherit clearance. The diagram is explanatory; [`skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md`](skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md) and [`TECHNICAL_SPECIFICATION.md`](TECHNICAL_SPECIFICATION.md) remain authoritative.

The installable skill is instruction-only. The reference decision engine, fixture/oracle checks, runtime scorer, and release governance are maintainer tools; they are not shipped inside the runtime skill. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for component boundaries and trust assumptions.

## Initial platform scope

Four ecosystems are in scope. There are five host-surface IDs because ChatGPT has two separate deployment routes:

| Ecosystem | Host surface(s) | Package / route | Initial validation sequence | Runtime status |
|---|---|---|---|---|
| **ChatGPT** | `chatgpt-skills`; `chatgpt-gpt` | Skills archive for eligible plans; Custom GPT adapter for plans without Skills | Not in the initial validation pair | Both `NOT-TESTED` |
| **Claude** | `claude-ai` | Skill archive or `.skill` package | 1 | `NOT-TESTED` |
| **Google Gemini** | `gemini-app` | Skill archive or folder, subject to the host's current upload options | 2 | `NOT-TESTED` |
| **GitHub Copilot** | `github-copilot` | `skillscout-safety-gate/` skill folder | Not in the initial validation pair | `NOT-TESTED` |

These are target integration routes, not compatibility claims. They follow the sources listed in [`governance/surfaces.json`](governance/surfaces.json), read on 2026-12-10 (vendor documentation, plus one community report); none has been exercised at runtime. A route may be called supported only after its required runtime evidence is recorded and [`RELEASE_STATUS.md`](RELEASE_STATUS.md) marks that exact surface `SUPPORTED`. The release gate cannot mark any surface `SUPPORTED` while the networked fixture suite is empty, regardless of how the core fixtures score; [`RELEASE_STATUS.md`](RELEASE_STATUS.md) records its size. That file is generated by the release gate and must not be edited by hand.

## Evidence status

Four kinds of evidence are kept apart. At the date recorded under [Status](#status), only the first qualifies as release evidence for this release candidate.

| Evidence | State for v1.2.1-rc.1 |
|---|---|
| **Local governance checks** (offline): package integrity, reference decision-engine invariants, fixtures and oracles, mutation checks, scorer self-test, reproducible build | Recorded as passing in [`docs/TESTING_AND_EVIDENCE.md`](docs/TESTING_AND_EVIDENCE.md); rerun them with the commands under [Verification](#verification). They test the specification and its reference engine, not any host platform. |
| **Shadow runs**: authoring-time model runs used to find defects early | Not release evidence. Run by sub-agents of one model on earlier release-candidate drafts, so they do not transfer to this release ([`tests/shadow-runs/`](tests/shadow-runs/SHADOW_RUNS_2026-12-10.md)). |
| **Runtime platform tests**: raw model output on a named host surface, scored against frozen fixtures | None recorded; all five surfaces are `NOT-TESTED` ([`tests/records/`](tests/records/README.md)). |
| **Independent audit**: review by someone other than the maintainer and the authoring assistants | None completed. A local, non-independent audit summary exists: [`docs/FINAL_AUDIT_SUMMARY_v1.2.1-rc.1.md`](docs/FINAL_AUDIT_SUMMARY_v1.2.1-rc.1.md). |

The offline fixtures exercise fail-closed outcomes only: their oracles expect HOLD, REJECT, or DO-NOT-ADOPT. No positive recommendation (ADOPT or LIMITED-TRIAL) has been demonstrated end to end on any host, and networked replacement discovery has not been tested; those paths await a networked suite that does not exist yet.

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

Many chat surfaces cannot retrieve raw files with completeness information, so Track A candidates there usually stay `INCOMPLETE` and the run ends `NO-INSTALL`. Without any retrieval tools, SkillScout can reject on content it reads verbatim but cannot clear anything. This is fail-closed behaviour, not a defect.

See [`SECURITY.md`](SECURITY.md), [`docs/SECURITY_AND_TRUST_MODEL.md`](docs/SECURITY_AND_TRUST_MODEL.md), and [`skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md`](skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md).

## Build packages (maintainers only)

End users should **not** build or assemble the package. Maintainers can reproduce the installable archives from the repository root with Python 3.9+ (standard library only):

```bash
python3 -I governance/build_release.py
```

The build writes to `dist/`: the Claude/Agent Skills package (`skillscout-safety-gate-v1.2.1-rc.1-skill.zip`, plus a byte-identical `.skill` copy), the ChatGPT Custom GPT package, `DIST_SHA256SUMS.txt`, and a source archive. The skill ZIP contains one top-level `skillscout-safety-gate/` folder with `SKILL.md` and the two references. Upload only the skill ZIP or `.skill` file to Claude; **never upload the source archive as a runtime skill**. The command also rewrites tracked records `RELEASE_DIGESTS.txt` and `FILE_HASHES_SHA256.txt`; do not commit generated `dist/` or cache files.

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

The checks print PASS and exit 0 on success; the plain build (second command) prints the archive digests instead, after which `git diff --exit-code RELEASE_DIGESTS.txt FILE_HASHES_SHA256.txt` must report no change. CI runs these commands plus that check on pushes to `main` and on every pull request. Its workflow is named `release`, but the release job runs only for a `v*` tag, so a passing run is not a release.

These offline checks test package integrity, deterministic decision invariants, fixtures/oracles, mutation resistance, scoring contracts, and release-gate consistency. They do **not** establish compatibility on ChatGPT, Claude, Gemini, or Copilot. Runtime evidence is tracked in [`docs/TESTING_AND_EVIDENCE.md`](docs/TESTING_AND_EVIDENCE.md) and [`RELEASE_STATUS.md`](RELEASE_STATUS.md).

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
- [Technical specification](TECHNICAL_SPECIFICATION.md)
- [User guide: models, effort and prompt library](docs/USER_GUIDE.md)
- [Claude installation guide](docs/INSTALL_CLAUDE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Product DNA](docs/PRODUCT_DNA.md)
- [Decision model](docs/DECISION_MODEL.md)
- [Automatic replacement](docs/AUTOMATIC_REPLACEMENT.md)
- [Security and trust model](docs/SECURITY_AND_TRUST_MODEL.md)
- [Testing and evidence](docs/TESTING_AND_EVIDENCE.md)
- [Runtime test runbook](tests/RUNTIME_TEST_RUNBOOK.md)
- [Research contribution](docs/RESEARCH_CONTRIBUTION.md) and [research status](research/README.md) (working paper in preparation; not peer-reviewed)
- [Changelog](CHANGELOG.md) · [Release history](docs/RELEASE_HISTORY.md) · [Owner decisions](OWNER_DECISIONS.md)

## Maintainers and contribution

Before reviewing or changing this repository, read [`AGENTS.md`](AGENTS.md) and [`.github/copilot-instructions.md`](.github/copilot-instructions.md). They define protected product invariants, audit-first workflow, and approval boundaries.

**Licence:** Apache-2.0  
**Maintainer:** Fia Dhatul Prima Kusuma  
**Canonical repository:** [fiakusuma-spec/skillscout-safety-gate](https://github.com/fiakusuma-spec/skillscout-safety-gate).

Release status, package digests, and attestation information must be read from the versioned repository records. Repository visibility is separate from product release: no stable release, tag, GitHub Release, or build attestation is claimed for this release candidate. The digests show artefact integrity and reproducibility only; they are not a signed attestation of origin.
