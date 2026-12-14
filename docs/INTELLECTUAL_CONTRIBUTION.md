# SkillScout Safety Gate: Intellectual Contribution Record

**Conceptual governance framework, evidence record and research trajectory**

> **Living document.** This record is a dated working statement. It is not final and does not claim to be a complete account of the project's contributions. It is updated at project milestones (section 12), and every contribution claim in it must be traceable to evidence listed in [`INTELLECTUAL_CONTRIBUTION_EVIDENCE_MAP.md`](INTELLECTUAL_CONTRIBUTION_EVIDENCE_MAP.md).

| Field | Value |
|---|---|
| Record version | 1.3 (documentation correction and snapshot update; the first repository edition was 1.2); baseline text is the maintainer's working statement v1.1 of 13 December 2026 |
| Evidence status date | 14 December 2026 (UTC) |
| Project role (owner-stated) | Project Founder and Intellectual Contributor |
| Attribution name | Fia Dhatul Prima Kusuma, S.H., M.H. |
| ORCID | [0009-0004-9627-7027](https://orcid.org/0009-0004-9627-7027) |
| Project repository | https://github.com/fiakusuma-spec/skillscout-safety-gate |
| Status | Internal portfolio and research record. Not a peer-reviewed publication and not a novelty-validated one. |
| Owner approval | Version 1.2: commit authorised by the owner on 13 December 2026, by written instruction. The owner's G9 confirmations and ratification decisions of the same date are recorded (section 1, section 6.2, Evidence Map claim G9). Version 1.3: prepared on the owner's written instruction and proposed through a pull request; it takes effect only if the owner approves and merges it. This is the owner's authorisation and is not an independent review. |
| Release status of the project | Release candidate (v1.2.1-rc.1); see [`../RELEASE_STATUS.md`](../RELEASE_STATUS.md) |

---

## 1. Executive statement

SkillScout Safety Gate is a developing project concerned with the evidence-based evaluation of AI tools and skills for a stated user need. Its central design ambition is to make safety and suitability decisions understandable to non-specialist users while preserving rigorous internal controls, explicit treatment of uncertainty, and efficient interaction.

The project is guided by three product commitments: **Simple to Use**, **Rigorous Underneath** and **Efficiency by Design**. In practical terms, users should receive a comprehensible decision, a reason for that decision, material risks and uncertainties, relevant alternatives and a next step. Underlying evaluation should remain evidence-based and fail-closed: insufficient evidence must not be converted into an unsupported PASS. Efficiency should reduce repeated questions and unnecessary evaluation without weakening safety requirements.

The Project Founder and Intellectual Contributor is **Fia Dhatul Prima Kusuma, S.H., M.H.** What the repository verifies is that the Project Founder is the maintainer and author of record (Evidence Map, claim G1). The Project Founder states that the problem orientation, governing product principles, requirements, acceptance expectations and development and validation priorities described in this record reflect the Project Founder's direction, in the narrowed form the owner confirmed on 13 December 2026 (quoted below). That is the owner's own statement about the owner's own intellectual contribution (claim G9). It is not an independent verification, and it is limited to the four items listed under G9 in the Evidence Map. It does not extend to any other contribution, to implementation, tests or audit, or to the contributions of others. On 13 December 2026 the owner confirmed each of the four items individually, in the narrowed form quoted below. The product blueprint it refers to has not been located (open item O-01), no independent record of where the ideas originated is held (O-17), and some decision records were made by an AI delegate (O-04). The role concerns intellectual leadership and product direction as stated by the owner. It does **not**, by itself, claim sole authorship of software code, sole execution of all tests, sole responsibility for every technical implementation, or the role of independent security auditor.

**Owner statements of 13 December 2026** (claim G9; level OWNER-STATEMENT; each item narrowed by the owner and quoted exactly; not independent verification):

- **G9-a:** "I defined the project's problem orientation as reflected in my working statement and project documents."
- **G9-b:** "I provided intellectual direction for the product principles. The documented principles are a synthesis, and I do not claim sole authorship of every formulation."
- **G9-c:** "I shaped the project's requirements and acceptance expectations as reflected in the owner roadmap and acceptance documents."
- **G9-d:** "I set development and validation priorities as reflected in the owner roadmap and documented owner decisions."

The current evidence supports a bounded description: the decision-governance foundation has automated-test evidence from local governance checks, while real-host runtime validation, user-comprehension testing and external pilot evidence remain outstanding. The project should be presented as a **developing, owner-directed and AI-assisted governance framework and prototype**, not as a fully validated product or a certified security solution. Section 6.2 defines what "owner-directed and AI-assisted" does and does not mean here.

## 2. Project purpose and design commitments

### 2.1 Problem orientation

AI tools and skills may appear useful or popular while still presenting security, privacy, reliability or deployment risks. A useful evaluation process must therefore avoid collapsing every consideration into a single popularity or quality score. It must make the basis of a decision visible, distinguish what is known from what is unknown, and avoid representing the absence of evidence as evidence of safety.

The product blueprint seeks to make this evaluation accessible to users who may not have specialist cybersecurity knowledge, including students, lecturers, workers, small businesses and legal professionals. The product is intended to convert an ordinary-language description of a need into a clear decision and practical next step, while retaining stricter evaluation logic behind the user-facing explanation. The blueprint itself has not been located in the course of this review. It is known only through the records listed in the Evidence Map (sources X1 and X3), so statements that the blueprint specifies something rest on those summaries. The repository's own product statement names researchers, educators, developers, students and organisations as target users ([`PRODUCT_DNA.md`](PRODUCT_DNA.md)).

### 2.2 Three governing commitments

| Commitment | Intended meaning | Qualification as of the evidence status date |
|---|---|---|
| **Simple to Use** | Users describe needs in ordinary language and receive a clear decision, rationale, key risks, alternatives and next step. | Partly implemented. The output schema defines a plain-language summary (R0) but still requires the full R0 to R9 report for every run; there is no standalone default report. R0 does not cover all eight elements of the blueprint's intended report. |
| **Rigorous Underneath** | Security evaluation is evidence-based and non-compensatory. Uncertainty or insufficient evidence must not be treated as PASS. | The most strongly evidenced area, at the level of the reference engine and local governance checks. This is not host validation, independent audit or certification. |
| **Efficiency by Design** | Avoid repeated questions, unnecessary evaluation and unrequested technical detail. | Largely not yet implemented in the repository tree. Clarification guidance is minimal and there is no presentation-depth control. |

### 2.3 Intended user-facing report

The blueprint specifies an eight-element default report:

1. Identity of the evaluated tool or skill.
2. Decision.
3. Plain-language rationale.
4. Functional fit for the stated need.
5. Main risks.
6. Evidence and uncertainty.
7. Alternatives.
8. Recommended next step.

This is the intended product standard, not a claim that the current implementation delivers all eight elements. The element-by-element comparison with the current R0 specification is in the Evidence Map, section 5.

## 3. Intellectual contributions and their status

The record separates intellectual design from implementation maturity. A feature can be conceptually defined while being only partly implemented or not yet validated on a real host.

The areas below describe the project's documented design. That the Project Founder directed these design ideas is the owner's statement, in the narrowed form of 13 December 2026 (claim G9). The documented principles are a synthesis, and no sole authorship of every formulation is claimed. It has not been independently verified, because the blueprint is not located and no independent dated record of the origin of the ideas is held (O-01, O-17). What the repository itself verifies is what the documents and tests in the repository contain.

Each area below uses these evidence labels, defined in the Evidence Map: **VERIFIED-REPO** (checked against the repository tree at the snapshot commit), **HISTORICAL** (stated in a dated record about an earlier baseline and not re-verified here), **OWNER-DOC** (stated in an owner-held document that is not in this repository), **PLANNED** and **ABSENT**.

### 3.1 Contribution A: A user-centred, evidence-led model for AI tool and skill evaluation

**Contribution.** The project frames AI tool and skill evaluation as a decision-support task rather than a popularity ranking. It seeks to combine a comprehensible user-facing decision with rigorous internal assessment and efficient interaction.

**Intellectual significance.** The framing connects three concerns often presented separately: usability, safety discipline and operational efficiency. The design requires the system to explain a decision without diluting the underlying controls.

**Status.** Documented as a design commitment. The evaluation-not-ranking stance is VERIFIED-REPO ([`PRODUCT_DNA.md`](PRODUCT_DNA.md), [`DECISION_MODEL.md`](DECISION_MODEL.md)). The three-commitment framing and the eight-element report are OWNER-DOC. The user-facing experience is incomplete: the eight-element default report and the adaptive interaction protocol are not implemented or validated.

### 3.2 Contribution B: Non-compensatory security gates and fail-closed treatment of insufficient evidence

**Contribution.** Material security conditions are treated as non-compensatory gates. A favourable score, strong functional fit or popularity signal must not offset a material security blocker. When evidence is insufficient, the system preserves uncertainty through a HOLD or incomplete state rather than manufacturing a PASS.

**Intellectual significance.** The design separates a safety decision from an aggregate measure of desirability, and makes epistemic uncertainty part of the decision output instead of a footnote or a silent approval.

**Evidence status.**
- *Repository tree (VERIFIED-REPO, at the snapshot commit in section 5.1).* The reference engine and local governance checks pass in continuous integration: 572,312 security vectors, 400 eligibility vectors, 81 suitability vectors and 54 recommendation tuples; 16 of 16 engine mutants detected; scorer self-test accepting one valid report and rejecting 23 mutated reports. See [`TESTING_AND_EVIDENCE.md`](TESTING_AND_EVIDENCE.md).
- *Historical baseline (HISTORICAL).* The internal consolidation audit of 12 December 2026 reported the same test counts and a passing governance check for pull request #3 of the earlier working repository. That pull request is not part of the repository history. The figures are reported here as history and are not offered as the current validation result.

**Boundary.** These results are evidence about the tested rules and test suite. They do not establish that every attack class is covered, that any host behaves correctly, or that the project is independently certified. The vector count must not stand in for a description of the tested properties and limitations.

### 3.3 Contribution C: Separation and consistency of decision layers

**Contribution.** The documented decision model distinguishes security decision, clearance, eligibility, suitability, recommendation, score and rank, together with track, tier and maturity as classification attributes. Automated checks are intended to prevent downstream summaries from contradicting the governing decision.

**Intellectual significance.** The model resists treating "useful", "eligible", "recommended" and "safe" as interchangeable. A recommendation or score should not rewrite a security decision.

**Evidence status.** The separation and the engine and schema consistency checks are VERIFIED-REPO ([`DECISION_MODEL.md`](DECISION_MODEL.md), [`TESTING_AND_EVIDENCE.md`](TESTING_AND_EVIDENCE.md)). User comprehension of the distinctions has not been tested. The number of internal layers is not itself evidence that the explanation is understandable.

### 3.4 Contribution D: Evidence-aware host and release governance

**Contribution.** Compatibility and runtime claims must follow recorded evidence. A host that has not been tested remains NOT-TESTED, and release status is generated from inspectable records rather than asserted.

**Intellectual significance.** Evidence status becomes a governance condition for product claims. It makes the limits of validation visible and avoids assuming that one host's result generalises to another.

**Evidence status.** The release-gate mechanism passes its check in continuous integration, and [`RELEASE_STATUS.md`](../RELEASE_STATUS.md) is generated from it (VERIFIED-REPO). All five host surfaces are NOT-TESTED with zero runtime records. The distinction between the documented scope, the acceptance target, the reference surface and the owner's initial validation targets is in section 5.3.

**Boundary.** The project has a tested mechanism for representing release status. It has no empirical evidence of successful runtime operation on any host.

### 3.5 Contribution E: Alternatives and fallback under the same safety standard

**Contribution.** A negative or HOLD decision should not end the assistance. Where appropriate, the system identifies alternatives and assesses them under the same gates. It must not invent replacements. When no qualifying alternative is supported by evidence, it states that limitation.

**Status.** The alternative-discovery rules, the SEARCH-UNAVAILABLE and NO-QUALIFYING-ALTERNATIVE states and the fixture for unavailable retrieval are VERIFIED-REPO ([`AUTOMATIC_REPLACEMENT.md`](AUTOMATIC_REPLACEMENT.md), [`REPLACEMENT_FLOW.md`](REPLACEMENT_FLOW.md)). The networked replacement tests NRT-REP-01 to NRT-REP-07 are NOT-TESTED. The "safer manual path" fallback is **partially available**. When a run ends `NO-INSTALL`, the output schema (section R6) and the rubric (section 11) require a manual workflow or instruction-only alternative written only from the user's request, with no candidate text and no third-party installation. Fixture `FX-10` has an oracle for this alternative (VERIFIED-REPO). The complete safer-manual-path design in the owner's roadmap is not in the repository tree (OWNER-DOC, PLANNED). The fallback's runtime behaviour has not been tested: no runtime run is recorded. Open item O-06 remains open. Version 1.2 of this record described the fallback as absent; version 1.3 corrects that statement. This contribution is a documented design capability, not a runtime-validated result.

### 3.6 Contribution F: Adaptive clarification and progressive disclosure

**Contribution.** The intended interaction protocol is to read the user's prompt before asking questions, avoid asking for information already supplied, proceed when information is sufficient, ask only for missing information that could materially change the decision, and keep "unknown" as unknown. A Standard presentation by default and an Advanced presentation on request or when risk warrants, without hiding safety warnings, is also specified.

**Status.** These are defined requirements (OWNER-DOC) and remain incomplete. In the repository tree the skill instructions contain a single line on asking only for what is missing and needed. There is no behavioural fixture for adaptive questioning and no Standard/Advanced presentation control (ABSENT, verified by search). The execution-scope profiles described in the 12 December audit belong to the unmerged pull request and are not in the repository tree.

### 3.7 Consolidated contribution status

| Area | Design status | Implementation and evidence status (repository tree at the snapshot commit in section 5.1) |
|---|---|---|
| A. User-centred evaluation model | Documented | Partly implemented; no standalone default report |
| B. Non-compensatory, fail-closed gate | Defined and embodied in the design | Local governance checks pass in CI; not a certification or runtime guarantee |
| C. Decision-layer separation and consistency | Documented architecture and invariants | Engine and schema consistency tested; user comprehension untested |
| D. Host and release evidence governance | Documented | Release-gate mechanism tested; zero runtime records; all five surfaces NOT-TESTED |
| E. Alternatives and fallback | Documented | Offline rules and fixture present; safer manual path partial (complete design PLANNED, runtime NOT-TESTED; O-06); networked tests NOT-TESTED |
| F. Adaptive clarification and Standard/Advanced | Specified requirement | Not implemented; no behavioural tests |

### 3.8 Recorded owner product decisions (supporting record)

The 12 December 2026 consolidation audit records three product decisions taken by the project owner after that report (OWNER-DOC, source X1, part 4A), and the owner recorded them in [`OWNER_DECISIONS.md`](../OWNER_DECISIONS.md) on 13 December 2026. They are decisions, not achievements, and none is yet implemented or validated:

1. A release path with two initial validation hosts, `claude-ai` and `gemini-app`, with other hosts following later.
2. Token-saving rubric work as a conditional priority that proceeds only if a governance parity test shows the concise rubric faithful to the full rubric.
3. Simplification of the internal decision model declared not urgent, to be reconsidered only on a verified gap and not on preference.

## 4. Conceptual synthesis: working governance principles

The principles below synthesise the project's documented design. They are a working conceptual statement for later research, not a claim that each is fully implemented or that its academic novelty has been established.

1. **Safety is a constraint, not a popularity-weighted preference.** A material security blocker cannot be neutralised by a favourable score, ranking or functional benefit.
2. **Insufficient evidence is decision-relevant.** Uncertainty is represented explicitly and not silently converted into approval.
3. **Safety, suitability and recommendation are distinct judgements.** A tool may be useful for a task while unsuitable or unsafe for a particular deployment.
4. **Validation claims must be host-specific and evidence-backed.** Untested environments stay NOT-TESTED until the corresponding acceptance evidence exists.
5. **User-facing simplicity must not weaken internal rigour.** A concise explanation translates technical findings and does not omit material risk or uncertainty.
6. **Efficiency is subordinate to decision quality.** Reduced interaction and token burden are valuable only when they do not bypass required checks or conceal uncertainty.

Principles 1 to 4 are VERIFIED-REPO in the product and governance documents. Principles 5 and 6 come from the owner's blueprint and roadmap (OWNER-DOC) and are not stated as such in the repository tree. A literature review is still required to determine which elements are established practice, which combinations are distinctive and whether the framework makes a defensible original contribution. No such review has been done.

## 5. Evidence, limitations and research readiness

### 5.1 Status snapshot

| Item | Value |
|---|---|
| Snapshot verified at commit | `a779f999817f6e98f783174d597429e53c92200ab217f1b49f8472752a273fb4` (51 commits in the repository history, counted with `git rev-list --count`; the tip of `main` when this snapshot was taken) |
| Final audit of 13 December 2026 | Performed at commit `142c6f99227a54174a0c85fc755fe7a4ebcad6444ed24943fe1573f8ebd34170` (43 commits); repository integrity check clean |
| Continuous integration at the snapshot commit | Run `49201337172`: governance job succeeded (13 steps); release job skipped by design |
| Commits between the version 1.2 snapshot and this snapshot | Seven commits after `7faadf1`, on 13 and 14 December 2026: the owner's ratification entry in `OWNER_DECISIONS.md` (`ed11b0b`); the `AUTHORS.md` role wording (`346a8b2`); this record with the Evidence Map (`0638228`); research version history (`4fabc87`); the README initial-validation wording (`9f12e62`) and its file-hash refresh (`92d69c5`); and the record of repository visibility in `governance/publication.json`, the regenerated `RELEASE_STATUS.md` and the file manifest, merged through pull request #4 (`a779f99`). None changes the engine, a fixture, a test or a governance script. |
| Commits after the snapshot | The documentation commit that introduces record and Evidence Map version 1.3 is made after this snapshot commit. This snapshot does not cover it. |
| Package status | RELEASE-CANDIDATE |
| Host surfaces | Five, all NOT-TESTED, zero runtime records |
| Independent audit, user study, external pilot | None recorded |

This snapshot describes one commit. It is replaced, not appended to, at each milestone review; earlier snapshots are preserved in the version history and in git.

### 5.2 Material limitations

- Runtime acceptance tests have zero recorded runs. No host is supported by recorded runtime validation.
- User comprehension and user acceptance have not been demonstrated.
- The eight-element plain-language report is not implemented as a default output.
- Adaptive clarification and Standard/Advanced presentation are absent from the repository tree.
- Networked alternative and fallback tests have not been run.
- No external user or organisational pilot is recorded.
- Neither the 12 December consolidation audit nor the local checks is an independent review. The owner's roadmap states that independent review has not been done and must not be treated as done.
- The materials reviewed do not establish novelty against the academic literature, legal ownership, independent replication or certification.
- The pull request that the 12 December audit examined is not part of the repository history. Statements drawn from it are historical.

### 5.3 Host targets: documented scope and initial validation targets

These five levels are different things and are kept apart.

| Level | Content | Source |
|---|---|---|
| Documented platform scope | Four ecosystems (ChatGPT, Claude, Google Gemini, GitHub Copilot) represented by five host-surface identifiers. `PROJECT_OVERVIEW.md` lists ChatGPT as the primary integration target; since commit `9f12e62` the README states the owner's initial validation sequence instead | [`README.md`](../README.md), [`PROJECT_OVERVIEW.md`](PROJECT_OVERVIEW.md) |
| Acceptance target | Five main hosts tested with the same acceptance tests | Owner's acceptance-target document (OWNER-DOC, source X2) |
| Reference surface | `claude-ai`, required for the package to be called RELEASED | [`governance/surfaces.json`](../governance/surfaces.json), [`OWNER_DECISIONS.md`](../OWNER_DECISIONS.md) |
| Owner's initial validation targets | `claude-ai` and `gemini-app` | Owner decision of 12 December 2026 (OWNER-DOC, sources X1 and X3) |
| Runtime status of every surface | NOT-TESTED, zero runs | [`RELEASE_STATUS.md`](../RELEASE_STATUS.md) |

The initial validation targets are an owner decision about the order of validation. They do not narrow the documented scope and are not compatibility claims. They were recorded in the repository's decision records on 13 December 2026 ([`OWNER_DECISIONS.md`](../OWNER_DECISIONS.md)). Commit `9f12e62` of 13 December 2026 replaced the README's primary-target wording for ChatGPT with this validation sequence. Whether that change records an owner decision awaits the owner's explicit confirmation (open item O-13, Evidence Map, section 6).

### 5.4 Proportionate project description

> **SkillScout Safety Gate is an owner-directed and AI-assisted AI safety-evaluation project maintained by its Project Founder. It has a documented decision-governance framework and a fail-closed security foundation checked by local governance tests. Cross-host runtime validation, user-comprehension testing and external pilot evaluation remain active validation requirements.**

'Owner-directed and AI-assisted' is used as defined in section 6.2.

The earlier working text called the project "independently initiated". The repository evidence does not establish independence from any other party or who originated the project, only that the Project Founder is the maintainer and author of record, so both "independently" and "initiated" have been removed from this description. Either may be restored only if the Project Founder states what it refers to and it can be traced to a record.

This description is updated only when new evidence is recorded. It must not be shortened into "fully validated", "universally compatible" or "certified secure".

## 6. Human, AI and technical contribution attribution

This record states the Project Founder's role as **Project Founder and Intellectual Contributor**. Four contribution classes are kept apart.

| Class | What may be attributed | Evidence to retain |
|---|---|---|
| Human intellectual leadership | Project origin, problem framing, product principles, requirements, prioritisation, acceptance expectations, final approval | Dated blueprint versions, owner decision records, approval records |
| AI-assisted work | Specific research, drafting, coding, test generation, analysis and documentation tasks actually performed with AI | Tool names where appropriate, dates, task descriptions, human review records |
| Software implementation | Code, schemas, test harnesses, CI configuration, repository changes | Commits, pull requests, contributor metadata, review history |
| Testing and audit | Test design, execution, interpretation, independent review | Test logs, CI records, audit reports, environment details |

**What the repository itself records.**
- The Project Founder and Intellectual Contributor is also the maintainer, with responsibility for review and approval ([`AUTHORS.md`](../AUTHORS.md); the role wording was amended on the owner's decision of 13 December 2026 and no longer states or implies sole authorship of code or implementation).
- AI assistance is recorded in the repository: a coding agent is credited as co-author on the source-import commit, an AI assistant is recorded as the delegate that made the 10 December 2026 licence, source and provenance decisions at the owner's instruction, and later documentation and repository-preparation commits carry an AI agent identity ([`OWNER_DECISIONS.md`](../OWNER_DECISIONS.md), git history).
- Commits under the Project Founder's name do not establish who wrote their content. This record does not infer personal authorship of code or tests from commit metadata.
- Decisions recorded in `OWNER_DECISIONS.md` were taken by an AI delegate on the owner's explicit instruction and are changeable by the owner. They show delegated decision-making on 10 December 2026, not independent human authorship of those decisions. On 13 December 2026 the owner recorded a separate, dated ratification entry in the same file (items 1 and 3 to 8 ratified; item 2 ratified for identity and ORCID, with the role wording amended). The ratification does not change who made the decisions on 10 December.

**AI systems are not positioned as academic authors and are not owners of the human intellectual contribution.** The disclosures above describe how the work was produced. They are not a claim that an AI system contributed to the intellectual record, and they do not give any AI system authorship or ownership of it. The co-author credit and commit identities listed above are exactly what Git records and are reproduced here as provenance. This record does not edit, remove or reinterpret them, and the commit history is not altered by it. AI assistance is disclosed accurately in any formal publication where required. The Project Founder remains responsible for reviewing outputs, verifying claims and approving the final work.

### 6.1 Provenance of the founder's contribution

The record keeps what the repository verifies apart from what the owner states.

| Statement | Basis | Level of verification |
|---|---|---|
| The Project Founder is the maintainer and author of record | [`AUTHORS.md`](../AUTHORS.md), [`NOTICE`](../NOTICE), [`CITATION.cff`](../CITATION.cff) | Verified in the repository (G1) |
| The Project Founder originated the problem framing, principles, requirements, acceptance expectations and priorities | The owner's own statement; the blueprint it refers to has not been located | Owner statement about the owner's own contribution. Not independently verified. Limited to the four items under G9 (G9, O-01, O-17) |
| Product decisions of 12 December 2026 | The consolidation audit, part 4A (owner document X1) | Owner document. Not independently verified (PD1 to PD3) |
| Licence, source and provenance decisions of 10 December 2026 | [`OWNER_DECISIONS.md`](../OWNER_DECISIONS.md) | Verified as recorded. Made by an AI delegate at the owner's instruction on 10 December 2026; ratified by the owner on 13 December 2026 in a separate dated entry, with item 2 amended (T2, O-04) |
| Independent verification of where the ideas originated | None held | Not available. Dated drafts, earlier blueprint versions or other contemporaneous records would be needed |

### 6.2 What "owner-directed and AI-assisted" means here, and how roles are divided

In this record, **owner-directed** means two things that the evidence supports, and nothing more:

1. **The maintainer holds approval authority.** The repository's agent rules require explicit maintainer authorisation for merges, release-status changes, tags and releases, and tell agents to leave changes unmerged until the maintainer approves them (claim G10). The owner's roadmap assigns trade-offs, policy approval, host selection, push, merge and release to the product owner (source X3, section 9).
2. **The Project Founder states that the direction of the work is the Founder's own** (claim G9; owner statement, not independently verified).

It does **not** mean that humans wrote the content, that every decision was made by a human, or that the human review of each item is recorded in the repository. Some steps were carried out by AI agents and are recorded as such.

| Participant | What is recorded | Status of the record |
|---|---|---|
| Project Founder and maintainer (human) | Maintainer and author of record. Merge commits for pull requests #1 and #2 carry the Founder's identity. As with all commit metadata, this does not show who wrote the merged content (T4). | Maintainership and merge identity verified in the repository (G1, G10). The direction of the ideas is the owner's statement (G9). |
| Coding agent | Co-author credit on the source-import commit. The owner's roadmap assigns implementation, local tests and patches to a coding agent. | The credit is verified in Git (T1). The roadmap assignment is a plan (OWNER-DOC), not a record of work done. |
| General-purpose AI assistants used for planning, consistency review and drafting | The owner's roadmap assigns planning, diff review and test-case preparation to such an assistant. The consolidation audit and the roadmap do not record who or what prepared them. | OWNER-DOC. No identity or task log is recorded. Not verified. |
| AI delegate, 10 December 2026 | Made the licence, maintainer, canonical-source, provenance, surface and version decisions in `OWNER_DECISIONS.md` at the owner's explicit instruction. | Verified as recorded (T2). **Ratified by the owner on 13 December 2026** in a separate dated entry (item 2 amended). The decisions were still made by an AI delegate on 10 December (O-04). |
| AI agent identity in Git, 11 to 13 December 2026 | Documentation and repository-preparation commits carry an AI agent identity. They were carried out step by step. The owner's approvals for those steps are held in the owner's private evidence log and are not in the repository. | Commits verified (T3). Approvals not verifiable from the repository. |

These facts are historical and are not changed by this record. The 10 December decisions were made by an AI delegate. On 13 December 2026 the owner recorded a separate, dated, append-only ratification entry in `OWNER_DECISIONS.md`. The original entries are unchanged. This record reports that entry and does not itself ratify anything.

### 6.3 Attribution safeguard

**Attribution safeguard.** The record supports intellectual and product leadership. It does not establish that the Project Founder personally wrote every code component, generated every test vector, executed every CI run or acted as security auditor. Those contributions are assigned only after the relevant commit and test provenance has been reviewed.

## 7. Relevance to AI legal and responsible AI work

On the evidence reviewed, SkillScout is not a legal-advice product, a legal-compliance certification tool or a validated legal-domain decision system. Its value for an AI-legal portfolio is the transferable governance work it demonstrates or is designed to demonstrate:

- **Policy-to-rule translation:** turning principles and user requirements into decision rules and acceptance criteria.
- **Evidence and uncertainty management:** distinguishing verified findings, documented requirements, incomplete evidence and untested environments.
- **Risk-based governance:** treating material security conditions as non-compensatory so that aggregate scores cannot conceal blockers.
- **Auditability and traceability:** connecting requirements, decision logic, test evidence, release status and documented limitations.
- **Human-centred explanation:** designing decision outputs for non-specialists without suppressing material warnings. This is a design intent, not a validated result.
- **Human accountability in AI-assisted work:** documenting which decisions remain human-owned and how AI-assisted output is checked.

### 7.1 Skill areas

AI governance; AI risk analysis; policy-to-control translation; safety evaluation; evidence assessment; requirements analysis; audit and traceability; responsible AI; human-in-the-loop governance; legal and regulatory issue spotting; technical documentation; cross-functional communication.

These are areas the project touches. They are not statements of demonstrated competence. An area becomes a demonstrated competency only to the extent it is supported by work samples, decisions, repository records or completed evaluations. A personal portfolio description of the Project Founder's role is kept in the owner's private documents and is not part of this record.

## 8. Potential research agenda

The project may support a future doctoral research agenda if its conceptual claims are placed in the relevant scholarship and evaluated with a reproducible method. The following is a candidate direction, not a research result and not a thesis proposal. The status of the research documentation is in [`../research/RESEARCH_STATUS.md`](../research/RESEARCH_STATUS.md).

### 8.1 Candidate research question

How can an evidence-based, non-compensatory governance model support reliable safety evaluation of AI tools and skills across heterogeneous deployment hosts, particularly when the available evidence is incomplete?

### 8.2 Candidate sub-questions

1. How should material safety conditions be represented so that aggregate utility or popularity scores cannot override them?
2. What decision treatment best preserves uncertainty when evidence is incomplete, stale or host-specific?
3. How can cross-host acceptance tests detect unjustified variation in safety decisions?
4. Which forms of plain-language explanation help non-specialist users understand a decision, its rationale and its uncertainty?
5. How should human accountability and AI assistance be recorded in the design, testing and maintenance of AI governance tools?

### 8.3 Candidate research design

A plausible path is a design-science project centred on the governance artefact, followed by staged evaluation:

- **Conceptual and doctrinal review:** map the framework against AI governance, safety assurance, risk management, software evaluation and human-computer interaction literature; identify overlaps and possible novelty.
- **Artefact specification:** formalise decision constructs, non-compensatory rules, uncertainty states, evidence requirements and traceability links.
- **Technical evaluation:** reproducible acceptance and adversarial test suites; selected hosts tested under the same scenarios; host-specific limitations reported.
- **User evaluation:** comprehension, clarification burden and usefulness tested with relevant user groups.
- **External pilot:** evaluation in a real organisational or professional workflow, subject to ethics, privacy and security requirements.

Methods and sample must be chosen to fit the final question. No user study, external pilot, comparative host evaluation or literature-based novelty claim is described as completed, because none has been conducted.

## 9. Development priorities and record-keeping

The owner's roadmap and the 12 December audit identify these priorities. All are PLANNED, and none is implemented in the repository tree:

1. Complete the standalone eight-element plain-language report and make it the default output.
2. Implement and test adaptive clarification so the system does not repeat questions and asks only for materially missing information.
3. Run manual acceptance tests and validate the selected initial hosts, or state release limitations explicitly until validation is complete.
4. Keep token-reduction work conditional on a governance parity test showing that any concise rubric is faithful to the full rubric.

For research and career evidence, keep a dated record of every material change with these fields: date and version or commit identifier; problem or requirement addressed; human decision-maker and rationale; AI assistance used and the specific task; files, code, tests and documentation changed; verification evidence and observed result; known limitations and follow-up.

Before any public archive or DOI deposit, conduct a repository security and licensing review. Do not publish API keys, access tokens, passwords, private or SSH keys, database or cloud credentials, session secrets, `.env` files, credential backups or unnecessary third-party personal data. If a real credential has entered Git history, deleting the latest copy is not enough: the credential must be revoked or rotated and the history cleaned.

## 10. Scope and integrity

This record states project direction, documented design contributions and the evidence status on the date above. Its technical baselines are (a) the repository tree at the commit in section 5.1, verified directly, and (b) the internal consolidation audit of 12 December 2026, which examined a pull request branch of the earlier working repository and the owner's acceptance-target document, and is used as history.

This record does not claim:

- that the project is complete or commercially validated;
- that any AI host has been tested;
- that external users or organisations have completed a pilot;
- that any design element is novel in the academic literature;
- that the Project Founder personally wrote all code or executed all tests, or acted as independent security auditor;
- that the Project Founder's account of where the project's ideas originated has been independently verified;
- that a DOI, repository record or public archive proves legal ownership, novelty or quality;
- that SkillScout is a security certification or a legal compliance opinion.

Any future claim must be traceable to a dated source, commit, test record or research result.

## 11. Source basis

Full details, including dates and verification notes, are in the Evidence Map, section 1.

- **X1.** *Laporan Konsolidasi: Blueprint v1.0 vs Repository (PR #3, v1.2.1-rc.1)*, audit-only mapping dated 12 December 2026. It examined a pull request branch of the earlier working repository at commit `f602acb`. That identifier does not resolve in this repository's history.
- **X2.** *Patokan Lulus*, the project acceptance-target document.
- **X3.** *SkillScout Remaining Work and Completion Roadmap v1.0*, dated 13 December 2026.
- **X4.** *SkillScout Product Needs Blueprint v1.0*, cited by X1 and X3. It was not located in the course of this review, so its content is known only through X1 and X3.
- **X5.** The maintainer's working statement of 13 December 2026, in two formats (version 1.0 as a document and version 1.1 as markdown).
- **Repository files** cited in the Evidence Map, section 1.

## 12. Living-document policy

This record follows the owner's decision of 13 December 2026 that it develops with the project until final release.

1. **Not final.** Nothing here is a complete or final account of contribution.
2. **Primary record.** This file remains the primary Intellectual Contribution Record and is updated incrementally. The Evidence Map is updated in the same commit.
3. **Milestone review.** At every significant milestone, evaluate whether it produced a conceptual, design, methodological, governance or product-decision contribution worth recording, and write the outcome in section 13, including when the outcome is "none".
4. **Traceability.** Every contribution claim must trace to evidence: blueprint, owner decision, specification, issue or pull request, commit, test, audit or validation result. A claim without evidence is recorded as an open gap in the Evidence Map, not as a contribution.
5. **Separation of contribution classes.** Owner contributions, code implementation, technical work by others and AI contributions are recorded separately (section 6).
6. **Plans are not achievements.** A planned item stays labelled PLANNED until its evidence exists. No validation, novelty, authorship or empirical result is claimed without evidence.
7. **History is kept.** Each revision adds a row to section 14. Superseded statements are not erased from git, and a correction states what was changed and why. Historical evidence is not deleted or overwritten.
8. **Review points.** Review and update this record at each major milestone: the first public pre-release, the first runtime evidence on any host, implementation of the planned report and clarification features, any user study or pilot, and any peer-reviewed output.
9. **Final consolidation.** Before the final release, consolidate this record and the research documentation so that they reflect the final product, the contributions that are proven and the limitations that remain.
10. **Consistency.** Documentation in this repository must stay consistent with internal evidence, the Apache-2.0 licence ([`../LICENSE`](../LICENSE), [`../NOTICE`](../NOTICE)), the attribution in [`../AUTHORS.md`](../AUTHORS.md) and [`../CITATION.cff`](../CITATION.cff), and the contribution policy in [`../CONTRIBUTING.md`](../CONTRIBUTING.md).

The target at final release is a mature, auditable and accountable Intellectual Contribution Record of the founder's intellectual contribution, without claiming sole authorship of all technical implementation.

## 13. Milestone review log

| ID | Date | Milestone | Review outcome | Evidence |
|---|---|---|---|---|
| M-01 | 2026-12-09 to 2026-12-10 | Earlier source-package versions (v1.1.2, v1.2.0 release candidates) | Recorded only through the changelog. Provenance of work before the repository existed is not in the repository, so no contribution is assigned from it. | [`../CHANGELOG.md`](../CHANGELOG.md) |
| M-02 | 2026-12-10 | Owner decision record created (licence, maintainer, canonical source, provenance method) | Governance decisions recorded. Decided by an AI delegate on the owner's instruction. Ratified by the owner on 13 December 2026 (M-14). | [`../OWNER_DECISIONS.md`](../OWNER_DECISIONS.md) |
| M-03 | 2026-12-11 | Repository created; v1.2.1-rc.1 source imported; landing and user-guide documentation merged | Product statement, decision model and testing documentation present in the repository. A coding agent is credited on the import commit. | git history; [`PRODUCT_DNA.md`](PRODUCT_DNA.md); [`DECISION_MODEL.md`](DECISION_MODEL.md) |
| M-04 | 2026-12-12 | Blueprint-versus-repository consolidation audit, with owner product decisions | Owner product decisions recorded (section 3.8). The audit is internal and not independent. Its subject is an unmerged pull request, so its statuses are historical. | Source X1 |
| M-05 | 2026-12-13 | Roadmap v1.0 and acceptance-target document | Plans and acceptance criteria recorded, all PLANNED. Definition of done separates release-scope completion from the long-term roadmap. | Sources X2, X3 |
| M-06 | 2026-12-13 | Repository preparation and CI baseline of the canonical repository | No new conceptual contribution. Approval-gated preparation steps recorded as a governance practice. CI passes on the repository tree. | CI runs recorded in the Evidence Map, section 2 |
| M-07 | 2026-12-13 | Research documentation status | No contribution claimed. Research agenda recorded as candidate only. | [`../research/RESEARCH_STATUS.md`](../research/RESEARCH_STATUS.md) |
| M-08 | 2026-12-13 | First repository edition of this record | Editorial and evidence review of the maintainer's working statement; statuses re-based on the repository tree. Commit authorised by the owner on 13 December 2026. | Section 14 |
| M-14 | 2026-12-13 | Owner ratification of the 10 December decisions; owner decisions of 12 December recorded; G9-a to G9-d confirmed in narrowed form | Items 1 and 3 to 8 ratified; item 2 ratified for identity and ORCID with the `AUTHORS.md` role wording amended. Attestation stays NOT-TESTED and all five surfaces stay NOT-TESTED. G9 stays OWNER-STATEMENT. No new technical contribution. Numbered after the planned items so that earlier IDs stay stable. | [`../OWNER_DECISIONS.md`](../OWNER_DECISIONS.md), Evidence Map G9 |
| M-09 | Not yet occurred | Repository made public; first pre-release tag | PLANNED. Review pending. | None yet |
| M-10 | Not yet occurred | First runtime evidence on a host | PLANNED. Review pending. | None yet |
| M-11 | Not yet occurred | Implementation of the plain-language default report and adaptive clarification | PLANNED. Review pending. | None yet |
| M-12 | Not yet occurred | User-comprehension study or external pilot | PLANNED. Review pending. | None yet |
| M-13 | Not yet occurred | Final release and final consolidation | PLANNED. Review pending. | None yet |

## 14. Version history

| Version | Date | Description | Reviewer |
|---|---|---|---|
| 1.0 | 2026-12-13 | Maintainer's working statement, document format. Held outside the repository. | Project Founder |
| 1.1 | 2026-12-13 | Maintainer's working statement, markdown. Held outside the repository. | Project Founder |
| 1.2 | 2026-12-13 | First repository edition after editorial and evidence review: (1) retitled as a living record; (2) "independently initiated" replaced, with the reason stated; (3) technical status re-based on the repository tree and kept separate from the historical audit of an unmerged pull request; (4) host targets split into documented scope, acceptance target, reference surface, initial validation targets and runtime status; (5) attribution section extended with what the repository itself records about AI assistance and delegated decisions; (6) claim traceability added through the Evidence Map; (7) living-document policy, milestone log and version history added; (8) internal version inconsistency in the source document control note resolved; (9) repository URL set to the canonical repository; (10) founder-contribution statements narrowed to what is verified, with the owner's statement and the open provenance items kept separate; (11) the personal portfolio description removed from this record; (12) AI attribution clarified; (13) "human-led" replaced throughout by "owner-directed and AI-assisted" on the owner's decision, with the term and the division of roles between human and AI defined in section 6.2 and the AI-delegate decisions stated as historical fact; (14) claim G9 limited to four listed items and marked as an owner statement; (15) the owner's narrowed confirmations of G9-a to G9-d recorded exactly (13 December 2026); (16) the owner's ratification of the 10 December decisions and recording of the 12 December decisions reflected, with the history of the AI delegate kept; (17) the amended `AUTHORS.md` role wording reflected (open item O-12 closed). Contribution areas A to F were preserved in substance. | Owner (commit authorised 13 December 2026) |
| 1.3 | 2026-12-14 (UTC) | Documentation correction and snapshot update, on the owner's written instruction: (1) the "safer manual path" is corrected from absent to partially available, keeping apart the partial fallback documented in the repository (`NO-INSTALL` manual workflow or instruction-only alternative, fixture `FX-10`), the complete design that is not in the repository and the runtime behaviour that is not tested; open item O-06 stays open (section 3.5, Evidence Map E4 and O-06); (2) the snapshot is replaced. Previous snapshot: commit `7faadf13241d76caf65248a1c9b370bdf3c99b42f4c6ee1be0ae9c8857969ec7`, 44 commits, CI run `49127503722`. New snapshot: commit `a779f999817f6e98f783174d597429e53c92200ab217f1b49f8472752a273fb4`, 51 commits, CI run `49201337172`, with the same test counts. The documentation commit of this version comes after the snapshot and is not covered by it; (3) statements that placed the `AUTHORS.md` amendment and the 13 December 2026 owner entry after the snapshot are re-dated against the commits that are now included in it; (4) the documented-scope statements now reflect that, from commit `9f12e62`, the README states the initial validation sequence; O-13 stays open pending the owner's explicit confirmation. The final audit of 13 December 2026 and earlier history are unchanged. | Pending owner review in a pull request |

**Open items before external submission.** Align the attribution name with the professional name used on the CV and academic records. Update all status statements against the latest repository and test evidence.
