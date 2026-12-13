# SkillScout & Safety Gate — Project Overview

**Current candidate:** v1.2.1-rc.1  
**Status:** RELEASE-CANDIDATE, not a stable release  
**Maintainer:** Fia Dhatul Prima Kusuma, S.H., M.H.  
**Canonical repository:** `https://github.com/fiakusuma-spec/skillscout-safety-gate`

SkillScout is a vendor-neutral framework for discovering and evaluating AI tools, agent skills, MCP servers, plugins, extensions, and integrations before adoption. It organises evidence about artefacts, permissions, dependencies, data flows, remote components, and task suitability into a traceable decision process.

## Problem

Users frequently have incomplete information about the tools they are asked to install or connect. The framework addresses this information asymmetry by separating what is verified, what is claimed, what is user-provided, and what remains unknown.

## Initial ecosystem scope

The initial product scope is four ecosystems: **ChatGPT, Claude, Google Gemini, and GitHub Copilot**. ChatGPT has two distinct deployment routes (`chatgpt-skills` and `chatgpt-gpt`), so the release records five host-surface IDs across those four ecosystems. ChatGPT is the primary integration target. This scope statement does not imply compatibility: all five surfaces remain `NOT-TESTED` for v1.2.1-rc.1.

## Design principles

- Non-compensatory, fail-closed security gate.
- Separate security decision, clearance, eligibility, task suitability, recommendation, scoring, and ranking.
- Inspect candidate material as untrusted data; do not execute candidate code or connect to candidate services.
- Require evidence and explicit re-review when artefacts, dependencies, or remote services change.
- Preserve human approval and user control.
- State limitations: this is an instruction-only review aid, not antivirus, sandbox, malware scanner, certification, or technical enforcement.

## Architecture

Option A remains the selected architecture: a lean cross-platform core with host-specific hardening profiles only when a platform provides enforceable boundaries and the profile has been tested. The core includes the runtime skill, rubric, output schema, a reference decision engine, governance checks, fixture/oracle generation, runtime scoring, and a release gate. The reference engine and governance tools are maintainer-side; the installable runtime remains instruction-only.

See [`ARCHITECTURE.md`](ARCHITECTURE.md) for the workflow diagram and component boundaries.

## Current evidence

RC.1 governance tests pass locally: package integrity, decision invariants over 572,312 security vectors, 42 offline fixtures/oracles (12 core and 30 extended), 16/16 mutation detection, scorer self-test (1 valid reply accepted and 23 mutations rejected), and reproducible build verification. These are local governance results, not live platform compatibility evidence.

Runtime compatibility on Claude, Gemini, ChatGPT Skills, ChatGPT Custom GPT, and GitHub Copilot remains `NOT-TESTED`. The two ChatGPT routes are counted as separate host surfaces within one ChatGPT ecosystem. RC.2 Round-5 shadow runs and RC.3 evidence do not automatically transfer to RC.1 because the runtime skill/output contract changed.

## Release boundary

v1.2.1-rc.1 remains a release candidate, not a stable release. Repository visibility, tags and build attestation are recorded in `RELEASE_STATUS.md` and `governance/publication.json`. Each of them requires the maintainer's explicit approval and, for attestation, successful execution of the release workflow.

## v1.2.1-rc.1 user-facing refinements

- R0 translates exact candidate decisions into plain language with scoped evidence and no absolute safety claims.
- When a requested candidate is not actionable, the skill checks the current inventory and performs one bounded supplemental replacement pass using available search tools. It recommends only an alternative that passed the same gate.
- The user does not repeat the search; no installation or connection is ever automated.


## User guidance

User onboarding, model/effort selection, and prompt starters are maintained in [USER_GUIDE.md](USER_GUIDE.md). Formal model/effort observations are recorded separately in [MODEL_EFFORT_EVIDENCE.md](MODEL_EFFORT_EVIDENCE.md). These documents do not alter the canonical security rubric, output schema, or platform release status.
