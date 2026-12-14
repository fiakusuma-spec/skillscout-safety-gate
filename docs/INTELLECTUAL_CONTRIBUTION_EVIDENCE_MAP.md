# Intellectual Contribution: Evidence Map

> **Living document.** This map links every contribution claim in [`INTELLECTUAL_CONTRIBUTION.md`](INTELLECTUAL_CONTRIBUTION.md) to specific evidence, records how each claim was checked, and lists the claims that still lack adequate evidence. It is updated in the same commit as the record, at each milestone.

Evidence status date: 14 December 2026 (UTC). Map version: 1.3, matching record version 1.3. Owner approval: version 1.2 was authorised by the owner on 13 December 2026. Version 1.3 was prepared on the owner's written instruction and is proposed through a pull request; it takes effect only if the owner approves and merges it.

## 0. Evidence labels

| Label | Meaning |
|---|---|
| **VERIFIED-REPO** | Checked directly against the repository tree at the commit in section 2. A reader can repeat the check. |
| **HISTORICAL** | Stated in a dated record about an earlier baseline (the 12 December 2026 audit examined an unmerged pull request of the earlier working repository). Not re-verified against the repository tree and not offered as current validation. |
| **OWNER-DOC** | Stated in a project document held privately by the owner and not in this repository. A reader cannot check it from the repository. |
| **PLANNED** | A requirement or plan. Not an achievement. |
| **ABSENT** | The thing was searched for in the repository tree and not found. The search is repeatable (section 8). |
| **OWNER-STATEMENT** | A statement by the project owner that is not independently verified, for example about who originated an idea. It is recorded as the owner's statement and is not presented as verified. |
| **MOVED** | The material was removed from the repository record and is kept elsewhere. The claim is not made in this record. |
| **POLICY STATEMENT** | A rule the record sets for itself. It is not a factual claim about the project. |
| **UNSUPPORTED** | No adequate evidence was found. The claim was removed or qualified in the record. |

## 1. Source register

### 1.1 Repository files

| ID | Path | Used for |
|---|---|---|
| R1 | [`../AUTHORS.md`](../AUTHORS.md) | Role wording (amended on the owner's decision of 13 December 2026 in commit `346a8b2`, which the snapshot in section 2 includes; before that commit it read "Author and maintainer"), maintainer responsibility |
| R2 | [`../OWNER_DECISIONS.md`](../OWNER_DECISIONS.md) | Owner decision record; reference surface; claimed surfaces |
| R3 | [`PRODUCT_DNA.md`](PRODUCT_DNA.md) | Purpose, target users, decision logic, non-compensation |
| R4 | [`DECISION_MODEL.md`](DECISION_MODEL.md) | Separation of decision layers; R0 may not alter R9 |
| R5 | [`TESTING_AND_EVIDENCE.md`](TESTING_AND_EVIDENCE.md) | Local governance results; evidence categories; unavailable runtime evidence |
| R6 | [`../RELEASE_STATUS.md`](../RELEASE_STATUS.md) | Package status; five surfaces NOT-TESTED, zero runs |
| R7 | [`../governance/surfaces.json`](../governance/surfaces.json) | Reference surface `claude-ai` |
| R8 | [`../skillscout-safety-gate/references/OUTPUT_SCHEMA.md`](../skillscout-safety-gate/references/OUTPUT_SCHEMA.md) | R0 specification; requirement for the full R0 to R9 report |
| R9 | [`../skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md`](../skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md) | Non-compensatory rules; replacement discovery (2.7); maturity and provenance attributes |
| R10 | [`../skillscout-safety-gate/SKILL.md`](../skillscout-safety-gate/SKILL.md) | Clarification guidance; replacement step; report step |
| R11 | [`AUTOMATIC_REPLACEMENT.md`](AUTOMATIC_REPLACEMENT.md), [`REPLACEMENT_FLOW.md`](REPLACEMENT_FLOW.md), [`../tests/REPLACEMENT_TEST_PLAN.md`](../tests/REPLACEMENT_TEST_PLAN.md) | Alternative and fallback design; NRT-REP-01 to 07 |
| R12 | [`../AMENDMENT_REGISTER_v1.2.1-rc.1.md`](../AMENDMENT_REGISTER_v1.2.1-rc.1.md) | NRT-REP tests listed as NOT-TESTED |
| R13 | [`FINAL_AUDIT_SUMMARY_v1.2.1-rc.1.md`](FINAL_AUDIT_SUMMARY_v1.2.1-rc.1.md) | Local audit of 11 December 2026; R0, replacement and scorer decisions |
| R14 | [`RESEARCH_CONTRIBUTION.md`](RESEARCH_CONTRIBUTION.md), [`../research/README.md`](../research/README.md), [`../research/RESEARCH_STATUS.md`](../research/RESEARCH_STATUS.md) | Research problem, claims boundary, research status |
| R15 | [`../README.md`](../README.md), [`PROJECT_OVERVIEW.md`](PROJECT_OVERVIEW.md) | Platform scope and priorities |
| R16 | [`../AGENTS.md`](../AGENTS.md) | Maintainer approval requirements for changes and releases |
| R17 | [`../CHANGELOG.md`](../CHANGELOG.md) | Earlier versions and dates |
| R18 | [`../CITATION.cff`](../CITATION.cff), [`../NOTICE`](../NOTICE), [`../LICENSE`](../LICENSE), [`../CONTRIBUTING.md`](../CONTRIBUTING.md) | Attribution, licence and contribution policy |
| R19 | Git history of the repository | Commit authorship, dates, co-author credit |

### 1.2 Owner-held documents (not in the repository)

File-store timestamps are the earliest dates this review could verify for each document. They are upload or modification times and do not prove when the content was first written.

| ID | Document | Dated | Verification note |
|---|---|---|---|
| X1 | *Laporan Konsolidasi: Blueprint v1.0 vs Repository (PR #3, v1.2.1-rc.1)* | Stated 2026-12-12; file store created 2026-12-12, modified 2026-12-13 | Read in full. Audit-only mapping of the blueprint against an unmerged pull request at commit `f602acb`. It does not record who or what prepared it. Includes the owner product decisions of part 4A. |
| X2 | *Patokan Lulus* (acceptance target) | File store created 2026-12-13 | Read in full. Eight criteria. Earlier existence is unproven. |
| X3 | *SkillScout Remaining Work and Completion Roadmap v1.0* | Stated 2026-12-13; file store created 2026-12-12 UTC | Read in full. A plan. Assigns roles to a planning assistant, a coding agent and the product owner (section 9) and states that independent review has not been done (section 2). |
| X4 | *SkillScout Product Needs Blueprint v1.0* (14 pages) | Unknown | **Not located.** Searched by title in the owner's file store without result. Known only through X1 and X3. |
| X5 | Maintainer's working statement, versions 1.0 (document) and 1.1 (markdown) | 2026-12-13 | Read in full. The two versions share their substance. Version 1.0 adds a positioning note, which this record retains in substance. Version 1.1 contains an internal inconsistency: the header says 1.1 and the document control note says 1.0. |

## 2. Verification snapshot

| Item | Result |
|---|---|
| Repository tree verified at commit | `a779f999817f6e98f783174d597429e53c92200ab217f1b49f8472752a273fb4` (the tip of `main` when this snapshot was taken); 51 commits, counted with `git rev-list --count` |
| Commits after the snapshot | The documentation commit that introduces map and record version 1.3 is made after this snapshot commit. This snapshot does not cover it. |
| Final audit of 13 December 2026 | At commit `142c6f99227a54174a0c85fc755fe7a4ebcad6444ed24943fe1573f8ebd34170`; 43 commits; repository integrity check clean; 0 broken relative links; one ORCID used consistently; Apache-2.0 intact |
| CI run at the snapshot commit | `49201337172`, event push on `main`: governance job succeeded (13 steps), release job skipped by design (it runs only on version tags) |
| CI run at the audit commit | `49125782671`: governance succeeded |
| CI run at the baseline | `49124097673` (on `f8882042…`): governance succeeded. No run exists for the earlier baseline commit; the cause is not established. |
| Test counts seen in the CI log | 572,312 security vectors; 16 engine mutants detected; 85 regenerated files; GOV-05 to GOV-09 pass |
| Counts per [`TESTING_AND_EVIDENCE.md`](TESTING_AND_EVIDENCE.md) | 400 eligibility vectors; 81 suitability vectors; 54 recommendation tuples; 42 fixtures (12 core, 30 extended); scorer self-test 1 accepted, 23 rejected |
| Host surfaces | Five, NOT-TESTED, zero runtime records, zero failed runs |
| Package status | RELEASE-CANDIDATE; build attestation: none |

CI is a hosted run of the project's own governance checks. It is not an independent audit.

## 3. Claim register

Claim IDs are stable. When a claim changes, keep its ID and record the change in the record's version history.

### 3.1 General claims (G)

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| G1 | The Project Founder is the maintainer and author of record | R1, R2 (maintainer row), R18 (NOTICE copyright, CITATION authors) | VERIFIED-REPO | This verifies the record of maintainership and copyright. It does not verify who originated the ideas; see G9. |
| G2 | The role is bounded to intellectual and product direction, with no sole-code-author claim | R1 states the maintainer's responsibility for review and approval (amended wording, commit `346a8b2`, included in the snapshot); the record's attribution safeguard | VERIFIED-REPO for the responsibility; the bound is the record's own statement | Before commit `346a8b2`, including at the version 1.2 snapshot commit `7faadf1`, R1 listed test design and documentation among the maintainer's responsibilities, which was wider than the role label. The owner amended R1 on 13 December 2026 and it no longer states or implies sole authorship of code or implementation (O-12 closed). |
| G3 | The project is owner-directed (as defined in record section 6.2) and AI-assisted | R19 (co-author credit on the source-import commit; later commits under an AI agent identity); R2 (AI delegate for the 10 December decisions); R16 (maintainer approval required); X3 section 9 | VERIFIED-REPO for AI assistance and approval rules; OWNER-DOC for roles | "Owner-directed" is used only in the narrow sense of record section 6.2: maintainer approval authority (G10) and the owner's statement of direction (G9). It does not mean humans wrote the content or made every decision. Decisions in R2 were made by an AI delegate and were ratified by the owner on 13 December 2026 (item 2 amended); see O-04 and O-18. |
| G4 | "Independently initiated" | None | **UNSUPPORTED** | Removed from the record, together with "initiated", which is also unverified. The description now says "maintained by". See O-08. |
| G5 | Three commitments: Simple to Use, Rigorous Underneath, Efficiency by Design | X1 part 1; X3 sections 1 and 15 | OWNER-DOC; ABSENT from the repository tree | The wording is not found anywhere in the repository. See O-02. |
| G6 | Working principles 1 to 4 | R3, R4, R6, R9 | VERIFIED-REPO | |
| G7 | Working principles 5 and 6 | X1, X3 | OWNER-DOC | Not stated as such in the repository tree. |
| G8 | Potential research agenda | R14; X5 | PLANNED | Candidate only. No literature review, user study, pilot or cross-host evaluation exists. |
| G9 | The Project Founder defined the problem orientation, provided intellectual direction for the principles (a synthesis, without a claim of sole authorship of every formulation), shaped the requirements and acceptance expectations, and set the development and validation priorities, each as narrowed by the owner on 13 December 2026 | The owner's statement. X4 (blueprint) is the document the statement refers to and was not located; X1 and X3 summarise it | **OWNER-STATEMENT**; OWNER-DOC for the summaries | **This is the owner's own statement about the owner's own intellectual contribution. It is not an independent verification.** It is limited to the four items in the G9 scope table below and is not extended beyond what the owner can confirm. The owner confirmed each item on 13 December 2026 in narrowed form (below). The confirmation is itself an owner statement and does not raise the level. Open items O-01 and O-17 stay open until a primary source or an adequate owner confirmation is on record. |
| G10 | The maintainer holds approval authority over merges, release-status changes, tags and releases | R16 (agent rules requiring explicit maintainer authorisation and leaving changes unmerged until approved); R19 (merge commits for pull requests #1 and #2 under the Founder's identity); X3 sections 9 and 14 | VERIFIED-REPO for the rules and merge identity; OWNER-DOC for X3 | The rules are verified as written. Commit identity shows who the merge is recorded under, not who wrote the content (T4). |

**G9 scope.** G9 covers only the four items the owner listed in the working statement of 13 December 2026. It does not cover implementation, tests, audit, any other contribution or the contributions of others. The owner confirmed each item on 13 December 2026 with the narrowed wording quoted below. A confirmation is the owner's statement about the owner's own contribution. It does not raise the level above OWNER-STATEMENT and is not independent verification.

| Item | Source of the statement | Level | Owner confirmation of this item |
|---|---|---|---|
| G9-a Defining the problem orientation | Working statement v1.1, section 1 | OWNER-STATEMENT | CONFIRMED, NARROW, 2026-12-13 |
| G9-b Articulating the governing product principles | Working statement v1.1, section 1 | OWNER-STATEMENT | CONFIRMED, NARROW, 2026-12-13 |
| G9-c Shaping the requirements and acceptance expectations | Working statement v1.1, section 1 | OWNER-STATEMENT | CONFIRMED, NARROW, 2026-12-13 |
| G9-d Setting priorities for development and validation | Working statement v1.1, section 1 | OWNER-STATEMENT | CONFIRMED, NARROW, 2026-12-13 |

**Narrowed statements, exactly as supplied by the owner on 13 December 2026** (all four choices were NARROW):

- **G9-a:** "I defined the project's problem orientation as reflected in my working statement and project documents."
- **G9-b:** "I provided intellectual direction for the product principles. The documented principles are a synthesis, and I do not claim sole authorship of every formulation."
- **G9-c:** "I shaped the project's requirements and acceptance expectations as reflected in the owner roadmap and acceptance documents."
- **G9-d:** "I set development and validation priorities as reflected in the owner roadmap and documented owner decisions."

### 3.2 Contribution A: user-centred, evidence-led model

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| A1 | Evaluation is decision support, not popularity ranking | R3, R4, R9 | VERIFIED-REPO | |
| A2 | Output is meant to be understandable to non-specialist users | R8 (R0 is "for non-technical readers"); R14 (problem statement); X1 part 1 | VERIFIED-REPO for the R0 intent; OWNER-DOC for the broader goal | The goal is a design intent. Comprehension is untested. |
| A3 | Intended users include students, lecturers, workers, small businesses and legal professionals | X1 part 1 | OWNER-DOC | R3 names researchers, educators, developers, students and organisations. The other groups are not in the repository. See O-03. |
| A4 | Plain-language output is partly implemented | R8 (R0 specified; the full R0 to R9 report is required in every run); R4 (R0 cannot alter R9) | VERIFIED-REPO | Element comparison in section 5. |
| A5 | The eight-element default report is the intended standard | X1 part 1; X3 section 6.1 | OWNER-DOC; PLANNED | Not implemented in the repository tree. |

### 3.3 Contribution B: non-compensatory, fail-closed gate

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| B1 | Security outcomes cannot be compensated by popularity, ratings, downloads, convenience or quality score | R3, R4, R9 (section 1 text), `governance/decision_engine.py` | VERIFIED-REPO | |
| B2 | Unknown or insufficient evidence is not treated as safe or PASS | R3, R5, R16 | VERIFIED-REPO | |
| B3 | The engine and local governance checks pass, with the counts in section 2 | CI run `49201337172`; R5 | VERIFIED-REPO | Local governance checks, not platform runtime tests or independent audit. |
| B4 | The same figures passed for pull request #3 on 12 December | X1 | HISTORICAL | The pull request is not in the repository history. |
| B5 | The checks do not establish coverage of every attack class, host behaviour or certification | R5 states they are not malware scanning, certification or proof of absence | VERIFIED-REPO | |

### 3.4 Contribution C: decision-layer separation and consistency

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| C1 | Security, eligibility, suitability, recommendation, scoring and ranking are separate | R4 | VERIFIED-REPO | |
| C2 | Clearance, track, tier and maturity are further attributes | R9 (maturity attributes, tiers, tracks); R3 (tracks); `governance/decision_engine.py` (clearance values) | VERIFIED-REPO | The record names these as classification attributes. The source text listed all ten concepts as distinguished layers. |
| C3 | Machine-level consistency is tested | R5; R13 (items 6 and 7); scorer self-test in CI | VERIFIED-REPO | |
| C4 | User comprehension of the distinctions is untested | No user study exists | ABSENT | |

### 3.5 Contribution D: evidence-aware host and release governance

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| D1 | Release status is generated from records and passes its check | `governance/release_gate.py --check` in CI; R6 | VERIFIED-REPO | |
| D2 | All five surfaces are NOT-TESTED with zero runs | R6 | VERIFIED-REPO | |
| D3 | Documented scope is four ecosystems and five surface identifiers | R15 | VERIFIED-REPO | |
| D4 | Reference surface is `claude-ai` | R2, R7 | VERIFIED-REPO | |
| D5 | The acceptance target is five main hosts tested with the same tests | X2 | OWNER-DOC | R2 lists the same five as claimed surfaces. |
| D6 | The owner's initial validation targets are `claude-ai` and `gemini-app` | X1 part 4A; X3 section 7.1; R2 (entry of 13 December 2026, commit `ed11b0b`, included in the snapshot) | OWNER-DOC; recorded in R2 | Recorded in R2 as an owner decision on 13 December 2026 (O-05 closed). It is an order of validation, not a compatibility claim. At the snapshot commit the README no longer calls ChatGPT "Primary": commit `9f12e62` of 13 December 2026 replaced that wording with the initial validation sequence. See O-13. |

### 3.6 Contribution E: alternatives and fallback

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| E1 | Alternatives are searched and assessed under the same gates | R9 (2.7); R10; R11; R13 | VERIFIED-REPO | |
| E2 | The system must not invent replacements and states SEARCH-UNAVAILABLE or NO-QUALIFYING-ALTERNATIVE | R8; R9; R11; fixture `FX-42` | VERIFIED-REPO | |
| E3 | NRT-REP-01 to 07 are NOT-TESTED | R11; R12 | VERIFIED-REPO | |
| E4 | A safer manual path is offered when no alternative qualifies | Partial fallback: R8 (section R6: on `NO-INSTALL`, only a manual workflow or instruction-only alternative written under rubric section 11); R9 (section 11, "NO-INSTALL alternative (R6)"); R10 (only the R1-derived instruction-only alternative when no candidate passes); fixture `FX-10` and its oracle. Complete design: X1 part 1; X3 section 6.3 | VERIFIED-REPO for the partial fallback; OWNER-DOC and PLANNED for the complete design | **Partially available.** The repository specifies a partial fallback: when the run outcome is `NO-INSTALL`, the report gives a manual workflow or instruction-only alternative written only from the user's request, with no candidate text and no third-party installation, labelled "Written by SkillScout from your request; not taken from any candidate." The complete safer-manual-path design described in the owner's roadmap is not in the repository tree. The fallback's runtime behaviour is NOT-TESTED: there are zero runtime records, and the `FX-10` oracle defines the expected output without evidencing any host run. Qualified in the record. See O-06. |

### 3.7 Contribution F: adaptive clarification and progressive disclosure

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| F1 | Clarification guidance exists but is minimal | R10 (step instructing to ask only for what is missing and needed) | VERIFIED-REPO | |
| F2 | There is no complete clarification protocol or behavioural test | Search of fixtures and oracles | ABSENT | One shadow-run file mentions clarification; shadow runs are authoring aids, not release evidence (R5). |
| F3 | There is no Standard/Advanced presentation control | Search of the repository tree | ABSENT | |
| F4 | Execution profiles QUICK, EFFICIENT and DEEP exist but are not presentation modes | X1 part 2, row 8 | HISTORICAL | The profile names are ABSENT from the repository tree. The statement in the working text describes the unmerged pull request. See O-07. |
| F5 | The intended protocol and Standard/Advanced behaviour | X1 part 1; X3 sections 6.2 and 6.4 | OWNER-DOC; PLANNED | |

### 3.8 Owner product decisions (record section 3.8)

| ID | Decision | Evidence | Label |
|---|---|---|---|
| PD1 | Two initial validation hosts | X1 part 4A item 1; X3 section 7.1; R2 (13 December 2026) | OWNER-DOC; recorded in R2 |
| PD2 | Token-saving rubric as a conditional priority behind a parity test | X1 part 4A item 2; X3 section 6.5; R2 (13 December 2026) | OWNER-DOC; recorded in R2; PLANNED |
| PD3 | Internal decision-model simplification declared not urgent | X1 part 4A item 3; R2 (13 December 2026) | OWNER-DOC; recorded in R2 |

### 3.9 Attribution and portfolio claims

| ID | Claim | Evidence | Label | Note |
|---|---|---|---|---|
| T1 | Coding-agent assistance in the source import | R19 co-author credit on the import commit | VERIFIED-REPO | |
| T2 | Licence, source and provenance decisions of 10 December were made by an AI delegate at the owner's instruction | R2 | VERIFIED-REPO | Ratified by the owner on 13 December 2026 in a separate dated entry in R2 (commit `ed11b0b`, included in the snapshot); item 2 amended. The history that an AI delegate made the decisions is unchanged. See O-04. |
| T3 | Documentation and repository-preparation commits carry an AI agent identity | R19 | VERIFIED-REPO | |
| T4 | Commit authorship under the founder's name does not show who wrote the content | R19 | VERIFIED-REPO | The record draws no authorship inference from it. |
| T5 | Portfolio description and competencies | Claims G1, G5, G9, A to F above; X3 | MOVED. The description is no longer in the repository record; it is kept in the owner's private portfolio documents | The skill areas in record section 7.1 are areas the project touches, not demonstrated competencies. They need work samples. See O-14. |
| T6 | AI systems are not positioned as academic authors or owners of the human intellectual contribution | The record's section 6 | POLICY STATEMENT | The co-author credit and commit identities in Git (T1, T3) are provenance and are not altered by the record. |

## 4. Host targets: five levels

| Level | Content | Evidence |
|---|---|---|
| Documented scope | Four ecosystems, five surface identifiers. `PROJECT_OVERVIEW.md` lists ChatGPT as primary; since commit `9f12e62` the README states the initial validation sequence instead | R15 |
| Acceptance target | Five main hosts with the same tests | X2; R2 (claimed surfaces) |
| Reference surface | `claude-ai` | R2, R7 |
| Owner's initial validation targets | `claude-ai`, `gemini-app` | X1 part 4A; X3 section 7.1; R2 (13 December 2026) |
| Runtime status | NOT-TESTED, zero runs, all five | R6 |

The source working text said "initial selected targets: Claude and Gemini" without saying how they relate to the five documented surfaces. The record now separates the levels.

## 5. R0 specification compared with the eight-element report

This is the reviewer's reading of the R0 specification in R8. The Project Founder should confirm it.

| # | Blueprint element | R0 specification | Reading |
|---|---|---|---|
| 1 | Identity of the tool | R0 is written per candidate; no identity element is specified | Not specified in R0 |
| 2 | Decision | "Practical verdict" for each candidate | Covered |
| 3 | Plain-language rationale | Verdict definitions and "Concerns and limits"; no required rationale statement | Partly covered |
| 4 | Functional fit | "Verified strengths" separates functional capabilities, but fit to the user's stated need is not required in R0 | Partly covered |
| 5 | Main risks | "Concerns and limits" separates security risk, missing evidence, licence, platform and task mismatch | Covered; no limit to material risks |
| 6 | Evidence and uncertainty | Inspection scope, evidence labels and scoped wording are required | Largely covered |
| 7 | Alternatives | "Replacement" appears when one is selected; nothing for the case where none qualifies | Partly covered |
| 8 | Next step | User steps are in R7 and only for actionable candidates; R0 does not carry them | Not specified in R0 |

R8 also requires R0 to R9 and sections A to I in every run, so R0 is not a standalone default. This is consistent with the statement in the record.

## 6. Claims without adequate evidence (open items)

Each item states what would close it. None of them is presented in the record as an achievement.

| ID | Open item | What would close it |
|---|---|---|
| O-01 | The blueprint (X4) was not located; every "the blueprint specifies" statement rests on X1 and X3 | Locate and archive the blueprint, or confirm that X1 and X3 faithfully summarise it |
| O-02 | The three-commitment framing exists only in owner documents (X1, X3) | Add a dated source statement to the repository, or deposit the blueprint |
| O-03 | Target user groups (lecturers, workers, small businesses, legal professionals) are not in the repository | Add them to the product statement through a normal change, or drop them from the record |
| O-04 | The 10 December decisions were taken by an AI delegate. **CLOSED 2026-12-13:** the owner recorded a dated ratification entry in `OWNER_DECISIONS.md` (item 2 amended). The history of delegated decision-making is unchanged | Closed; kept for history |
| O-05 | The initial hosts `claude-ai` and `gemini-app` were not recorded in the repository decisions. **CLOSED 2026-12-13:** recorded in `OWNER_DECISIONS.md` | Closed; kept for history |
| O-06 | The "safer manual path" fallback is only partially available. Corrected in version 1.3: version 1.2 described it as absent from the repository tree. (a) Documented in the repository: the `NO-INSTALL` manual workflow or instruction-only alternative (R8 section R6, R9 section 11, R10, fixture `FX-10`). (b) Not available: the complete safer-manual-path design in the owner's roadmap (X3 section 6.3). (c) Not tested: the fallback's runtime behaviour, with zero runtime records | The complete design implemented with a fixture, or removed from the record; runtime records for the fallback's behaviour. Still open |
| O-07 | Execution profiles and the UX and RISK-UX scenarios exist only in the unmerged pull request | Merge with evidence, or keep as history only |
| O-08 | "Independently initiated" has no supporting record | The Project Founder states what the independence refers to, with a record |
| O-09 | The 12 December audit does not record who or what prepared it, and it is not independent | Add authorship to the document, or keep it described as an internal, non-independent mapping |
| O-10 | Work before 11 December (versions 1.1.2 and the release candidates) has no authorship record in the repository | Dated notes, drafts or commits from before the repository existed |
| O-11 | The earliest verifiable dates of X1 to X3 are file-store timestamps of 12 to 13 December 2026 | Earlier dated copies, if they exist |
| O-12 | `AUTHORS.md` assigned the maintainer responsibility for test design, documentation and release decisions, which was wider than the role label in this record. **CLOSED 2026-12-13:** amended to "Project Founder and Intellectual Contributor; maintainer", with no statement of sole authorship of code or implementation. `CITATION.cff` still lists the founder as author, which is citation metadata and not a role claim | Closed; kept for history |
| O-13 | The README listed ChatGPT as the primary target while the owner's initial validation hosts are Claude and Gemini. Commit `9f12e62` of 13 December 2026, recorded under the owner's account, replaced the README wording with the initial validation sequence. Commit identity does not establish who made the decision (T4), so the item stays open until the owner explicitly confirms that the change was the owner's decision | The owner decides whether the README wording should change. Still open, pending the owner's explicit confirmation |
| O-14 | Portfolio competencies need work samples | Link each competency to a repository or work record |
| O-15 | Attribution name must match CV and academic records before external submission | The owner confirms |
| O-16 | Claude and Gemini runtime evidence, a user study and a pilot do not exist | Real test records |
| O-17 | No independent record of where the project's ideas originated is held. G9 rests on the owner's statement | Dated drafts, earlier blueprint versions, contemporaneous notes or other records, or an explicit owner confirmation that is recorded as a statement and not as verification |
| O-18 | Terminology. The owner decided on 13 December 2026 to use "owner-directed and AI-assisted" instead of "human-led"; the term is defined in record section 6.2. The 10 December decisions were made by an AI delegate and were ratified by the owner on 13 December 2026 (item 2 amended) | Closed; kept for history |

## 7. Open inconsistencies in the source material

1. The working statement's header says version 1.1 while its document control note says version 1.0 (resolved in the record's version history).
2. Test counts are consistent between X1 and the repository tree. The pull request those counts were reported for is not the repository tree.
3. `OWNER_DECISIONS.md` lists five claimed surfaces, X2 lists five hosts and the owner's initial validation targets are two (section 4). These are different levels, not contradictions. At the version 1.2 snapshot only the first was recorded in the repository. Since the owner's entry of 13 December 2026 (commit `ed11b0b`, included in the current snapshot), `OWNER_DECISIONS.md` also records the two initial validation targets. X2 is not in the repository.

## 8. How to repeat the checks

Run from the repository root at the snapshot commit. Exclude this map and the record, which contain the searched phrases.

```text
# Phrases expected to be absent from the repository tree
grep -rIl --exclude-dir=.git --exclude=INTELLECTUAL_CONTRIBUTION.md --exclude=INTELLECTUAL_CONTRIBUTION_EVIDENCE_MAP.md \
  -e "Simple to Use" -e "Rigorous Underneath" -e "Efficiency by Design" -e "QUICK" -e "RISK-UX" -e "UX-01" .

# Governance checks (the same commands CI runs)
python3 -I governance/build_release.py --verify
python3 -I governance/validate_package.py .
python3 -I governance/check_engine.py .
python3 -I governance/mutation_test.py .
python3 -I governance/fixture_source.py . --check
python3 -I governance/release_gate.py --check
python3 -I governance/score_runtime.py selftest
```

The first command is expected to print nothing. If a phrase starts to appear, update the corresponding claim.

### Canonical repository check

Every URL to the repository in the record and in this map is the canonical repository URL, `https://github.com/fiakusuma-spec/skillscout-safety-gate`. The canonical repository is identified by its numeric repository identifier and not by its name, because a name can be reassigned by renaming.

```text
gh api repos/fiakusuma-spec/skillscout-safety-gate --jq '.id'
# expected: 1495130644
gh api repos/fiakusuma-spec/skillscout-safety-gate/git/ref/heads/main --jq '.object.sha'
# expected: the commit under review
```

If the first command prints a different identifier, the name points to another repository and the URL must not be used as the canonical URL.

## 9. Update procedure

At each milestone in the record's section 13:

1. Re-run the section 8 checks and replace the snapshot in section 2.
2. Re-check every claim whose evidence changed and update its label. Never change a PLANNED claim to a verified one without the evidence.
3. Close or add open items in section 6.
4. Keep the claim IDs. Record any change in the record's version history.
5. Commit the record and this map together.
