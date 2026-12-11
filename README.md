# SkillScout & Safety Gate v1.2.1-rc.1

A skill finder for AI tools, agent skills, MCP servers, plugins and extensions. It vets every candidate through a fail-closed security gate before recommending anything, and it never installs, connects, authorises or pays for a candidate.

**Status: RELEASE CANDIDATE.** Read `RELEASE_STATUS.md` before claiming compatibility with any platform. A surface may be described as supported only when that file says SUPPORTED.

## Maintainer and AI-agent entry point
Before reviewing or changing this repository, read `AGENTS.md` and `.github/copilot-instructions.md`. They define the protected product invariants, audit-first workflow, and approval boundaries. Repository structure is documented in `docs/REPOSITORY_MAP.md`; the private GitHub upload procedure is in `docs/UPLOAD_TO_GITHUB.md`.

## What it does
1. Records your task, must-haves, must-not constraints, data sensitivity and platform.
2. Discovers candidates and inventories every one of them.
3. Inspects raw evidence without executing anything. It applies 10 security checks, 3 remote-component checks and 13 hard rules, then a deterministic decision table (D1–D6).
4. Checks licence terms, platform fit and your must-haves separately from security.
5. Recommends ADOPT, LIMITED-TRIAL, HOLD, REJECT or DO-NOT-ADOPT. Only actionable candidates are scored or ranked.
6. If a requested candidate fails, automatically finds and evaluates a bounded set of replacements in the same run. You do not have to repeat the search; no replacement is installed automatically.
7. Explains results in plain language (R0), with verified strengths, caveats and exact decision reasons.
8. Ends every report with machine-readable R9 blocks, so results can be tested automatically.

It is a review aid, not an antivirus, a malware verdict or technical enforcement.

## Target platforms
| Surface ID | Platform | Install file |
|---|---|---|
| `claude-ai` | Claude apps, custom skill | `dist/…-skill.zip` or `dist/skillscout-safety-gate.skill` |
| `gemini-app` | Gemini app, skills | `dist/…-skill.zip` or the extracted folder |
| `chatgpt-skills` | ChatGPT Skills (Business, Enterprise, Healthcare, Edu) | `dist/…-skill.zip` |
| `chatgpt-gpt` | ChatGPT custom GPT (plans without Skills) | `dist/…-chatgpt-gpt.zip` |
| `github-copilot` | GitHub Copilot agent skills | the folder `skillscout-safety-gate/` |

Steps for each surface are in `adapters/README.md`. Current test status is in `RELEASE_STATUS.md`.

## Package layout
- `skillscout-safety-gate/`: the runtime skill (SKILL.md and two references). Instruction-only; no code.
- `adapters/`: install guide, and the ChatGPT custom GPT adapter.
- `governance/`: the reference decision engine and the checks (validator, engine invariants, fixture generator, runtime scorer, release gate, deterministic build). Maintainers only; never shipped inside the skill.
- `tests/`: `ACCEPTANCE_TESTS.md`, `RUNTIME_TEST_RUNBOOK.md`, 42 synthetic offline fixtures with oracles, runtime records, and authoring-time shadow-run reports (`shadow-runs/`, not release evidence).
- `TECHNICAL_SPECIFICATION.md`, `DEFECT_CLOSURE_v1.1.2.md`, `AMENDMENT_REGISTER_v1.2.1-rc.1.md`, `BUILD_PROVENANCE_v1.2.1-rc.1.md`, `CHANGELOG.md`, `OWNER_DECISIONS.md`, `SECURITY.md`, `AUTHORS.md`, and `CITATION.cff`.
- `docs/`: project overview, Product DNA, release history, evidence limits, research contribution, replacement flow, and final audit disposition.
- `LICENSE` (Apache-2.0) and `NOTICE`.
- `AMENDMENT_REGISTER_v1.2.1-rc.1.md`, `BUILD_PROVENANCE_v1.2.1-rc.1.md`, `FILE_HASHES_SHA256.txt` (every file except itself), `RELEASE_DIGESTS.txt` (reproducible archive digests), `RELEASE_STATUS.md`.

## Verify the package (no network, Python 3.9+)
Run these in order from the unzipped source folder. The first command checks the committed digests; the second builds `dist/`, which the validator then inspects.
```text
python3 -I governance/build_release.py --verify
python3 -I governance/build_release.py
python3 -I governance/validate_package.py .
python3 -I governance/check_engine.py .
python3 -I governance/mutation_test.py .
python3 -I governance/fixture_source.py . --check
python3 -I governance/release_gate.py --check
python3 -I governance/score_runtime.py selftest
```
If you use git, `git diff` after the second command must show no change to `RELEASE_DIGESTS.txt` or `FILE_HASHES_SHA256.txt`.
These hashes prove internal consistency, not publisher identity. A build attestation is expected only after the owner authorises a tag and the release workflow succeeds. No attestation exists for this release candidate yet.

## Licence and maintainer
Apache-2.0. Maintainer: Fia Dhatul Prima Kusuma. Canonical source (existing private repository; public publication pending owner approval): `https://github.com/fiakusuma-spec/skillscout-safety-gate`.

## Project and research documentation

- [Project overview](docs/PROJECT_OVERVIEW.md)
- [Product DNA](docs/PRODUCT_DNA.md)
- [Testing and evidence](docs/TESTING_AND_EVIDENCE.md)
- [Research contribution](docs/RESEARCH_CONTRIBUTION.md)
- [Release history](docs/RELEASE_HISTORY.md)
