# Final Local Audit Summary — SkillScout & Safety Gate v1.2.1-rc.1

**Date:** 11 December 2026 (WIB)  
**Status:** RELEASE-CANDIDATE — NOT STABLE / NOT RELEASED  
**Baseline:** v1.2.0-rc.3  
**Scope:** H8 calibration, R0 plain-language summary, bounded same-run replacement discovery, local regression and reproducible-build audit.

## 1. Decisions

### Accepted and implemented

1. **H8 credential-handling calibration.** Explicit exposure of secrets to chat, prompts, logs, public issues, version-controlled source, source code, visible CLI arguments or unprotected destinations remains a BLOCKER when observed. A host-managed local `env`/configuration example alone is not a BLOCKER. Actual storage, access control and data flow must be assessed under S7. Unverified protections remain INCOMPLETE; a proposed chmod step is not proof.
2. **OAuth revocation evidence.** Missing instructions in the candidate README alone do not prove revocation is unavailable. The official IdP mechanism must be independently checked, and OAuth scopes/storage must still be acceptable.
3. **R0 plain-language summary.** The report must explain the exact R9 decision in plain language, show only evidence-scoped strengths, separate security risk from missing evidence and eligibility/task mismatch, and include copy-specific attribution when required. N/A is not a strength. Absolute claims that a candidate is safe, clean or malware-free are prohibited.
4. **Automatic replacement discovery.** If a requested/selected candidate is not ADOPT or LIMITED-TRIAL, SkillScout checks the current inventory and then performs at most one supplemental search pass of up to three additional Tier 1 candidates, when search/fetch tools are available. Every alternative receives the same full review, security gate, eligibility, platform and task-suitability checks. The user does not repeat the search manually.
5. **Replacement safety boundary.** Replacement is a recommendation only. No candidate is automatically installed, executed, connected, authorized, configured or paid for. Only a distinct, pinned, fully reviewed candidate with an actionable recommendation, ELIGIBLE status and SUITABLE task fit can be selected.
6. **Scorer regression.** R0/R9 consistency, replacement metadata and candidate-specific R7 permissions are checked. A candidate cannot be selected as its own replacement; an actionable replacement cannot unlock commands or links under the rejected original; the scorer self-test rejects these mutations.
7. **Candidate-scoped R7.** Each R3 entry has its own R7 heading whose recommendation must match R9; a non-actionable candidate block rejects commands, configs, live links and imperative operation steps, even if another candidate is actionable.

### Rejected

- Popularity, stars, downloads, features or convenience compensating for a security finding.
- Treating every `env` example as automatically BLOCKER, CONCERN or PASS without inspecting actual handling.
- Treating N/A as a positive strength.
- Calling any static-review candidate absolutely safe, clean or malware-free.
- R0 overriding a security decision, eligibility, suitability or R9 recommendation.
- Automatically installing, connecting, authorizing or configuring a replacement.
- Broad B1–B3 exemptions for public read-only APIs based only on the exploratory PaperQA2 observation.
- Changes to D1–D6, Q1–Q9, the non-compensatory security gate, track rules or other hard rules not implicated by the field evidence.

### Deferred for testing

- Whether a public read-only metadata API that receives no user-sensitive data should have a narrower remote-component assurance treatment. No generic B1–B3 exemption is made in this candidate.
- Successful networked replacement selection using commit-pinned public test candidates.
- Cross-platform consistency of H8, R0, and the replacement workflow.

## 2. Regression boundaries

| Existing function | Result |
|---|---|
| D1–D6 engine logic | Unchanged; GOV-05–GOV-09 PASS |
| Q1–Q9 score/ranking logic | Unchanged |
| Hard rules H1–H7 and H9–H13 | Unchanged |
| B1–B3 and Track A/B/MIXED requirements | Unchanged |
| E1/E2 and T1 separation | Unchanged; engine governance PASS |
| SAN-1–SAN-6 | Retained |
| No-operation boundary | Retained across skill, rubric, schema and adapter |
| R0/R9 summary consistency | Scorer checks candidate IDs and recommendations |
| Automatic replacement | Bounded flow specified; safe no-tools fallback covered by FX-42; successful networked selection NOT-TESTED |

The decision-engine source body is unchanged from RC.3 apart from its version annotation. The D1–D6 decision table and Q1–Q9 scoring/ranking section are unchanged.

## 3. Local validation evidence

| Test | Result |
|---|---|
| GOV-01–04, GOV-10–12 | PASS |
| GOV-05–09 decision engine | PASS |
| Security vectors | 572,312 |
| Eligibility vectors | 400 |
| Suitability vectors | 81 |
| Recommendation tuples | 54 |
| Fixtures / oracles | 42 / 42 |
| Fixture + oracle regeneration | 85 generated files matched |
| Engine mutation testing | 16/16 mutants detected |
| Runtime scorer self-test | 1 valid synthetic report accepted; 23 mutations rejected |
| Release status consistency | PASS — RELEASE-CANDIDATE |
| Reproducible skill and GPT archives | PASS |
| GitHub repository staging rebuilt from source | PASS (see handoff verification) |

These are local offline governance and packaging tests. They are not runtime compatibility tests, a malware scan, an independent external audit, or a safety certification.

## 4. Not established

The initial product scope is four ecosystems: ChatGPT, Claude, Google Gemini, and GitHub Copilot. The five host-surface IDs below reflect two distinct ChatGPT deployment routes (Skills and Custom GPT); they are not five separate ecosystems.

- Claude, Gemini, ChatGPT Skills, ChatGPT Custom GPT and GitHub Copilot remain NOT-TESTED for v1.2.1-rc.1.
- Positive networked replacement discovery has not been tested with public commit-pinned candidates.
- No new host runtime records were created.
- No independent external audit of v1.2.1-rc.1 has been completed.
- No public repository publication, tag, stable release or build attestation has occurred.
- No evaluated candidate was installed, executed, imported, connected or authorized during local validation.

## 5. Release decision

**Retain v1.2.1-rc.1 as RELEASE-CANDIDATE. Do not mark stable or claim platform support.** The candidate is locally coherent and reproducible, and its new user-facing workflow is specified with safety gates intact. Before stable release, run cross-platform runtime tests, test successful and failed replacement selection against commit-pinned fixtures, obtain an independent audit, and verify build attestation after owner-authorized publication.
