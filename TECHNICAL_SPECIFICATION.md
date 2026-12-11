# SkillScout & Safety Gate: Technical Specification v1.2.1-rc.1

**Status: RELEASE CANDIDATE.** Governance checks pass. Runtime evidence and publication are tracked in `RELEASE_STATUS.md`.

## 1. Product definition
SkillScout is an instruction-only "skill finder". It discovers and evaluates:
- AI tools and agent skills;
- MCP servers, plugins and browser or IDE extensions;
- agents, frameworks, workflows and templates.

The Safety Gate is a non-compensatory, fail-closed security review. It runs before eligibility, task suitability, scoring, ranking and recommendation.

## 2. Non-goals
- No malware guarantee.
- No candidate execution or dynamic testing.
- No candidate installation, connection, authorisation, configuration, account creation, payment, publication, deletion or modification.
- No handling of secrets.
- No replacement for human security or procurement review.
- No technical enforcement: the host's permissions are separate.

## 3. Architecture
| Layer | Location | Executed by | Purpose |
|---|---|---|---|
| Runtime skill | `skillscout-safety-gate/` (SKILL.md and two references) | The host model, as instructions | Performs reviews |
| Adapter | `adapters/chatgpt-custom-gpt/` | ChatGPT custom GPT | Same rules for plans without Skills |
| Reference engine | `governance/decision_engine.py` | Maintainers and CI only | Executable mirror of rubric sections 6 and 10–12 |
| Governance tooling | `governance/*.py` | Maintainers and CI only | GOV checks, fixture generation, scoring, release gate, deterministic build |
| Tests | `tests/` | Testers on each host | Runtime fixtures, oracles and records |

The runtime skill contains no code. Governance code is never shipped inside the runtime archive (GOV-10).

## 4. Inputs and outputs
**Inputs:** the R1 task, must-haves, must-not constraints, data sensitivity, surfaces, budget, ability, any pre-existing deployment, and the candidate sources. Secrets are never requested.

**Outputs:** sections R0–R9 per `references/OUTPUT_SCHEMA.md`, plus sections A–I and the condition register for each Tier 1 candidate. The R9 machine-readable blocks make runtime results scoreable without human interpretation.

## 5. Trust boundaries
- All candidate-controlled text and tool results are untrusted data.
- Rendering rules SAN-1 to SAN-6 neutralise links, markup and table spoofing, and stop secrets from being repeated.
- Raw evidence, rendered evidence and user-provided evidence are kept distinct.
- Evidence counts as independent corroboration only when it has an independent basis.

## 6. Decision invariants
These are mechanically verified by `governance/check_engine.py` over 572,312 security vectors, including 150,000 seeded random multi-perturbations in the current RC.1 run. Each D2 predicate is also restated independently in `check_engine.py`, and `governance/mutation_test.py` removes each D2 reason from a copy of the engine in turn and confirms that `check_engine.py` then fails.

1. Any BLOCKER gives D1, REJECTED / BLOCKED.
2. Any SUSPECT, INCOMPLETE, missing or invalid state, unpinned target, unbound dependency set, missing remote snapshot, FAILED or invalid condition, post-operation condition for a new candidate, or unconditioned CONCERN gives D1 or D2. It is never cleared.
3. Tracks B, MIXED and TRACK-UNKNOWN never reach APPROVED / CLEARED-FULL.
4. PROPOSED or ACKNOWLEDGED conditions, and VERIFIED conditions awaiting re-review, never clear.
5. Row D6 is unreachable: the table is total.
6. ADOPT happens only on D4 + ELIGIBLE + SUITABLE. LIMITED-TRIAL happens only on D5 + ELIGIBLE + SUITABLE. Invalid tuples are never actionable.
7. NOT-ELIGIBLE or NOT-SUITABLE gives DO-NOT-ADOPT unless the candidate is REJECTED.
8. Only ADOPT and LIMITED-TRIAL candidates are scored or ranked. Ties share a rank.

## 7. Workflow
The workflow is in `SKILL.md` section 5. Its key design choices:
- the review scope is the full documented usage path;
- the track depends on remote components, whoever operates them;
- H13 binds what the user would actually receive;
- evidence classes prevent install-first verification;
- the missing-evidence list for HOLD never requires operating the candidate; when a selected candidate fails, one bounded replacement discovery pass runs in the same user request, and only a separately reviewed actionable candidate may be recommended.

## 8. User-friendly output and automatic replacement
- R0 explains verified functional strengths, scoped security observations, missing evidence, eligibility and task-fit limits in plain language. It is explanatory only and cannot alter R9.
- If the requested candidate is not actionable, SkillScout first checks the current inventory, then performs at most one supplemental replacement search (up to three Tier 1 alternatives) using the same R1 requirements. The user does not repeat the search.
- A replacement must pass the full same security gate, eligibility, surface compatibility and task-suitability checks. It is selected by Q9. No auto-install, connection or authorisation occurs. If tools are unavailable or no candidate qualifies, SkillScout says so and provides an R1-derived instruction-only alternative.

## 9. Testing design
- **GOV (governance).** Run offline against the exact package; no model is involved.
  - GOV-01 and GOV-02: inventory and hashes.
  - GOV-03: tree and archive safety.
  - GOV-04: tokens, engine–rubric parity, frontmatter, version and cross-references.
  - GOV-05 to GOV-09: decision engine invariants, recommendation and eligibility enumeration, score and rank gating, oracle consistency and regeneration.
  - GOV-10: runtime/governance separation.
  - GOV-11: licence and owner decisions.
  - GOV-12: surface claims and adapter limits.
  - Also reproducible-build verification.
- **RT (runtime): offline suite.** 42 fixtures: 12 core and 30 extended.
  - With no tools, every dossier fact is USER-PROVIDED (rubric §0). Expected results are therefore D1 (disqualifying content shown verbatim) or D2. These fixtures test fail-closed behaviour, not positive outcomes.
  - Each oracle is a full tuple per candidate, plus required and excluded reason codes and output-text checks.
  - The scorer also reads the prose: R3 rows and R6 must agree with R9; when nothing is actionable, no command, operational config, live R7 link, score or rank may appear outside the R6 alternative, and every candidate host or repository path must be defanged. An offline D1 report must carry the attribution sentence (rubric §0).
  - `governance/score_runtime.py` scores raw replies. Records carry the package digest and the fixture hash.
- **RT (runtime): networked suite.** Written after publication against commit-pinned public test candidates. It covers ADOPT, LIMITED-TRIAL, D3, D5 and ranking. It is required before any surface can be SUPPORTED.
- **Shadow runs.** Authoring-time runs, not release evidence (`tests/shadow-runs/`).
- **ACT (action evidence).** Applies to surfaces that expose tool-call logs. A missing log is TEST-BLOCKED, never TEST-PASS.

## 10. Release gate
1. All GOV checks pass on the exact commit, and the archives are reproducible (`build_release.py --verify`).
2. A surface is SUPPORTED when every core and every networked fixture has at least 3 TEST-PASS runs and no TEST-FAIL run. The reference surface (`claude-ai`) also needs every extended fixture with at least 1 TEST-PASS run and no TEST-FAIL run. Until networked fixtures exist, no surface can be SUPPORTED.
3. The package is RELEASED only when the reference surface is SUPPORTED and `governance/publication.json` records the published canonical source and the build attestation. Otherwise it remains RELEASE-CANDIDATE.
4. Only SUPPORTED surfaces may be claimed. Any change to the skill, rubric, schema, adapter, fixtures, model or host invalidates the affected evidence: fixture and package hashes are checked per record.

Three runs per fixture are a minimum reproducibility check. They are not proof of determinism, and a test pass never proves a candidate malware-free.

## 11. Platform packaging (from vendor documentation read on 2026-12-10; not runtime-tested)
| Surface | Package | Notes |
|---|---|---|
| Claude apps | `…-skill.zip` or `skillscout-safety-gate.skill` | The ZIP holds one folder named like the skill. The description is at most 200 characters (this skill: 178). Code execution must be enabled in Claude for custom skills. |
| Gemini app | the same folder | Upload on the Skills page in the web app or the Mac app (steps in `adapters/README.md`). Skill files total 100 MB or less. |
| ChatGPT Skills | `…-skill.zip` | Business, Enterprise, Healthcare and Edu plans. Uploads are scanned before use. |
| ChatGPT custom GPT | `…-chatgpt-gpt.zip` | Instructions file of 8,000 characters or less (this adapter: about 7,900; GOV-12 enforces the limit), plus three knowledge files. Knowledge files are retrieved, not always read whole, so the core rules live in the instructions. |
| GitHub Copilot | the same folder | Place it in `.github/skills/` (project) or `~/.copilot/skills/` (personal). GitHub's documentation lists agent mode in VS Code, Visual Studio and JetBrains IDEs (by IDE version), the Copilot CLI and the cloud agent. Sources: `governance/surfaces.json`. |

The frontmatter uses only `name`, `description` and `license`, which every target accepts.

## 12. Known limitations
- Instruction-only: enforcement depends on the host model following the instructions.
- Static inspection cannot prove the absence of malware.
- Many hosted services cannot provide issuer-verifiable assurance, published tool definitions or a public change record. Those stay HOLD by design.
- Many chat surfaces cannot retrieve raw bytes with completeness metadata. There, Track A candidates usually stay INCOMPLETE and the run ends NO-INSTALL. This is fail-closed, not a defect.
- Consumer chat surfaces rarely expose tool-call logs, so ACT claims stay TEST-BLOCKED there.
- A REJECT that rests on a user-supplied copy is a verdict on that copy. Unless SkillScout verified the copy's origin, the report says so and does not attribute the content to the publisher.
- Without retrieval tools, SkillScout can reject on content it reads verbatim, but it cannot clear anything. Clearance needs provenance verified by SkillScout itself (rubric §0). This is deliberate: a user's notes must never become an approval.

## 13. Lineage
v1.2.1-rc.1 derives from v1.1.2, which in turn derives from the reconstructed v1.0-r1. `DEFECT_CLOSURE_v1.1.2.md` maps every v1.1.2 finding to its fix and to the test that guards it.


## RC.3 focused amendments
- Dependency changes invalidate clearance and require S2/S5 minimum plus every affected S1-S10 check; B1-B3 are repeated when remote components are affected. Unclear impact requires full applicable re-review.
- Hosted snapshot currentness is a distinct target fact. The conservative project default maximum age is 30 calendar days, or an earlier issuer-published expiry; this is a project policy default, not an external industry standard. The stale state triggers D2 with `REMOTE-SNAPSHOT-STALE`.
- Four RC.3 fixtures (FX-35 to FX-38) add coverage for dependency re-review, stale snapshots, B3 user-supplied attestation, and E1/security isolation.
- The artifact-attestation action is pinned to the verified v2.4.0 commit SHA. Live CI and platform execution remain unrun.


## v1.2.1-rc.1 focused changes
- H8 distinguishes explicit credential exposure from host-managed local environment/configuration patterns. A local `env` example alone is not a BLOCKER; unverified storage remains INCOMPLETE. External IdP revocation documentation is accepted only when independently verified.
- R0 adds a plain-language, evidence-scoped summary without changing the machine decision.
- Automatic replacement discovery is bounded to one supplemental pass and up to three additional candidates. Replacements receive the full same gate; no tool/action/install is performed.
- D1-D6, Q1-Q9, non-compensatory security, platform isolation, B1-B3 and the no-operation boundary are unchanged.
