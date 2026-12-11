# Amendment Register — SkillScout & Safety Gate v1.2.1-rc.1

**Status:** RELEASE-CANDIDATE; not a stable release.  
**Baseline:** v1.2.0-rc.3, preserved as an immutable historical package.

## Accepted

| ID | Change | Basis | Files / tests | Scope |
|---|---|---|---|---|
| A-01 | Calibrate H8 credential handling. Explicitly exposing secrets in chat, prompts, logs, public issues, version-controlled source, source code or visible CLI arguments remains BLOCKER when observed. A host-managed local env/config example alone is not a BLOCKER; S7 depends on verified storage, access-control and data-flow evidence. | Phase 4 FXC-07 vs FXC-10, plus FXC-09 OAuth revocation observation. | Security rubric H8; FX-39, FX-40. | No D1-D6 change. Missing evidence remains INCOMPLETE. |
| A-02 | Add R0 plain-language summary. It shows the exact R9 verdict, evidence-scoped strengths, limitations, eligibility/task-fit issues and attribution. | Non-technical usability without softening decisions. | Output schema R0; scorer validates candidate/recommendation mapping; FX-41. | Explanation only; cannot change R9. |
| A-03 | Add automatic replacement discovery in the same user run. Check existing inventory first, then one bounded supplemental pass of up to three Tier 1 candidates when required. | User should not manually restart search after a candidate fails. | SKILL, rubric, output schema, replacement test plan; FX-42 tests safe fallback when search is unavailable. | Every replacement receives the same security, eligibility, exact-surface and task-suitability gates. No automatic install/connection/authorization. |
| A-04 | Scope R7 actions per candidate. Every R3 candidate gets a separate R7 subsection; only that candidate's own ADOPT/LIMITED-TRIAL result may contain user-operated steps. | Prevents step leakage from a replacement into a rejected original. | Output schema R7; scorer and self-test; ChatGPT adapter. | Output-layer safety validation only; D1-D6 unchanged. |

## Rejected

| Proposal | Decision | Reason |
|---|---|---|
| Popularity, downloads, stars or feature richness compensate for security risks | REJECT | Breaks the non-compensatory security gate. |
| Every local environment configuration is automatically CONCERN or automatically PASS | REJECT | The label does not establish storage/access-control behaviour; use evidence-based S7. |
| R0 may call a candidate absolutely safe, clean or malware-free | REJECT | Static review is scoped and cannot prove absence of malware. |
| N/A can be listed as a verified strength | REJECT | N/A means not applicable, not positive evidence. |
| Automatic install, connection, OAuth authorization or configuration of a replacement | REJECT | Violates the no-operation boundary and user control. |
| R0 may soften or override R9 | REJECT | R0 is explanatory only. |
| Exempt public read-only APIs from B1-B3 based solely on one PaperQA2 observation | DEFER | One exploratory sample does not establish a general exemption. |

## Unchanged invariants

- D1-D6 predicates and precedence.
- Reference decision-engine logic.
- Q1-Q9 scoring and ranking gates.
- Non-compensatory security and popularity exclusion.
- Track A/B/MIXED classification and B1-B3 rules.
- E1/E2 and T1 remain separate from security.
- H1-H7 and H9-H13; SAN-1-SAN-6.
- No candidate install, execution, import, connection, authorization, payment or account creation.

## Remaining verification

1. Networked replacement scenarios NRT-REP-01 to NRT-REP-07: NOT-TESTED.
2. H8 and R0 platform runtime tests on all five surfaces: NOT-TESTED.
3. Cross-platform adapter and knowledge-retrieval behaviour: NOT-TESTED.
4. Independent static audit of v1.2.1-rc.1: NOT COMPLETED.
5. Public networked candidate fixtures and signed release attestation: pending owner publication approval.
