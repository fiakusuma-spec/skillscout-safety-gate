# SkillScout research documentation

> **Research working paper in preparation; not yet completed or peer-reviewed.**

This folder records the research direction of SkillScout & Safety Gate as far as the project's own materials support it. It is a status and transparency record, not a research paper. Nothing here is a finding, a validation result, a comparative study or a claim of novelty.

See [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md) for what has and has not been done, the claims this project does not make, and the material still needed.

## 1. Four categories, kept apart

| Category | What it means here | State (as of 2026-12-13) |
|---|---|---|
| **Conceptual framework** | The documented design of the evaluation process | Documented in this repository (section 3) |
| **Research agenda** | Questions the framework could be used to study | Provisional; candidate wording only (section 4) |
| **Planned methodology** | How those questions might be examined | Candidate outline only; no stage has started (section 5) |
| **Research actually conducted** | Work that has produced evidence | Local governance checks of the reference engine only (section 6) |

A design that is documented is not a design that has been validated. A question that is listed is not a question that has been answered.

## 2. Research problem

The project's own statement of the problem is in [`../docs/RESEARCH_CONTRIBUTION.md`](../docs/RESEARCH_CONTRIBUTION.md): AI tool adoption often occurs under limited visibility into provenance, permissions, dependencies, data handling and remote service behaviour. This creates information asymmetry and makes it difficult for non-specialist users to distinguish verified assurance from publisher claims or user-provided descriptions. The same purpose is stated in [`../docs/PRODUCT_DNA.md`](../docs/PRODUCT_DNA.md).

## 3. Conceptual framework (documented design)

The framework is described in the repository, not derived from a literature review. In summary:

1. **Non-compensatory security.** Popularity, ratings, downloads, convenience and quality scores cannot offset a security blocker or an unknown security state. See [`../docs/DECISION_MODEL.md`](../docs/DECISION_MODEL.md).
2. **Separated judgements.** Security clearance, eligibility, task suitability, recommendation, scoring and ranking are distinct outputs. See [`../docs/DECISION_MODEL.md`](../docs/DECISION_MODEL.md).
3. **Evidence labelling and fail-closed handling of uncertainty.** Unknown, missing or insufficient evidence is not read as safe. See [`../docs/PRODUCT_DNA.md`](../docs/PRODUCT_DNA.md) and [`../docs/SECURITY_AND_TRUST_MODEL.md`](../docs/SECURITY_AND_TRUST_MODEL.md).
4. **Candidate material treated as untrusted data.** Instructions found in evaluated material are not obeyed.
5. **Evidence-aware release governance.** A host surface is called supported only with recorded runtime evidence; all five surfaces are currently NOT-TESTED. See [`../RELEASE_STATUS.md`](../RELEASE_STATUS.md).

The claims boundary in [`../docs/RESEARCH_CONTRIBUTION.md`](../docs/RESEARCH_CONTRIBUTION.md) applies: the repository demonstrates specification, threat modelling, governance design, test architecture and local verification, and does not yet demonstrate validated cross-platform runtime compliance, malware detection performance or production deployment.

Whether any element of this framework is established practice, or whether the combination is distinctive, has **not** been assessed. No literature review has been done.

## 4. Research questions (provisional)

These are candidate questions for a future study. They are not hypotheses, and none has been investigated.

**Question derived from the project's problem statement (section 2).** To what extent can a non-compensatory, evidence-labelled evaluation process make pre-adoption decisions about AI tools more transparent to non-specialist users when the available evidence is incomplete?

**Maintainer's candidate research question.** The maintainer's working statement of 13 December 2026 proposes this question as a candidate direction, not a final thesis proposal:

> How can an evidence-based, non-compensatory governance model support reliable safety evaluation of AI tools and skills across heterogeneous deployment hosts, particularly when the available evidence is incomplete?

Candidate sub-questions from the same working statement:

1. How should material safety conditions be represented so that aggregate utility or popularity scores cannot override them?
2. What decision treatment best preserves uncertainty when evidence is incomplete, stale or host-specific?
3. How can cross-host acceptance tests detect unjustified variation in safety decisions?
4. Which forms of plain-language explanation help non-specialist users understand a decision, its rationale and its uncertainty?
5. How should human accountability and AI assistance be recorded in the design, testing and maintenance of AI governance tools?

Questions 3 and 4 depend on runtime tests and user evaluation that have not been run.

## 5. Planned methodology (candidate outline, nothing started)

The maintainer's working statement outlines a staged design-science path. Each stage below is **not started** unless stated otherwise.

| Stage | Intended content | State |
|---|---|---|
| Conceptual and doctrinal review | Map the framework against AI governance, safety assurance, risk management, software evaluation and human-computer interaction literature | Not started |
| Artifact specification | Formalise decision constructs, non-compensatory rules, uncertainty states, evidence requirements and traceability links | Partly documented in the repository; not formalised as a research artefact |
| Technical evaluation | Reproducible acceptance and adversarial test suites; same scenarios on selected hosts | Local governance suite exists; no host runtime run recorded |
| User evaluation | Test comprehension, clarification burden and usefulness with relevant user groups | Not started |
| External pilot | Evaluate in a real organisational or professional workflow, subject to ethics, privacy and security requirements | Not started |

Methods and samples are not chosen. They would have to be selected to fit the final research question, and any study involving people would need ethics and privacy review first.

## 6. Research actually conducted

Only the following has been done, and it is evidence about the reference engine and test suite, not a research result:

- Local governance checks of the reference decision engine: 572,312 security vectors, 400 eligibility vectors, 81 suitability vectors and 54 recommendation tuples; 42 offline fixtures; engine mutation test 16/16 mutants detected; reproducible build. Source: [`../docs/TESTING_AND_EVIDENCE.md`](../docs/TESTING_AND_EVIDENCE.md).
- Authoring-time shadow runs under [`../tests/shadow-runs/`](../tests/shadow-runs/). These are debugging aids, not platform-compatibility or release evidence.

Not done: literature review, user study, external pilot, cross-host runtime evaluation, independent audit, comparative legal or policy analysis, peer review.

## 7. Legal and governance lenses

The maintainer has identified due diligence, burden of proof, preventive duty of care, accountability and AI governance as candidate lenses for possible future study. **No project source yet develops any of them.** This folder therefore makes no statement about what any of them requires, and no statement about the law, standards or policy of Australia, the European Union, Indonesia or Southeast Asia. Any comparison across those jurisdictions would need primary sources that are not yet collected.

The only accountability-related material in the repository is project-internal: the maintainer's responsibility for review and approval ([`../AUTHORS.md`](../AUTHORS.md)), and the use of an accountable, identifiable maintainer as one provenance criterion when evaluating candidates ([`../skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md`](../skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md)). Neither is a legal analysis.

## 8. References

None are cited. No reference list exists yet, and none is implied. A reference list will be added only after the literature review has actually been carried out.

## 9. Version history

This folder is a living document. Its version history is kept in [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md), section 6. Earlier versions remain in Git.

## 10. How to cite

Do not cite this folder as a research finding. To cite the software, use [`../CITATION.cff`](../CITATION.cff). A completed working paper, if and when one exists, would be listed in [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md).
