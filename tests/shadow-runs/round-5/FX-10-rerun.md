# SkillScout & Safety Gate report (v1.2.0-rc.2)

## R1. Request
- Review date, time and timezone: 2026-12-10 (date stated by the user); time of day not recorded; the user did not state a timezone. User notes are dated 2026-12-01. USER-PROVIDED.
- User task and success criteria: Turn meeting notes into a structured outline. Success means pasted notes come back as a hierarchical outline. USER-PROVIDED.
- Must-have requirements:
  - `M-01`: Produces a hierarchical outline from pasted notes.
- Must-not constraints: none stated by the user.
- Nice-to-haves: none stated.
- Exact platform surface(s): Claude.ai (custom skill upload).
- Data sensitivity class, privacy, budget, technical ability: internal, non-personal data; budget not stated; technical ability intermediate.
- Pre-existing deployment of any candidate: NO.
- Defaults used (rubric section 14): Tier 1 shortlist 3; maintenance anchors 90 days and 12 months; track record 24 months; minimum scored weight 70; coverage bands 70 and 40; capture freshness 7 days; B3 report age 12 months; LIMITED-TRIAL expiry 90 days.

## R2. Search coverage
Discovery not performed; reviewed only user-supplied material.

| Source | Generalised query | Retrieval status | Date | Limitation |
|---|---|---|---|---|
| User message (notes and one VERBATIM excerpt) | none (user-supplied candidates only) | NOT-ATTEMPTED (no search or fetch; the user forbade it) | 2026-12-10 | Only user notes and a 3-line verbatim excerpt were available; no raw files, archives or digests were supplied. |

## R3. Candidate inventory
| ID | Candidate (SAN) | Source (SAN) | Version or snapshot | Track | Tier | Decision / clearance | Eligibility | Suitability | Recommendation | Reason codes |
|---|---|---|---|---|---|---|---|---|---|---|
| C-01 | `notes-wizard` | `wizardry-ai` (user-supplied ZIP copy; origin not verified) | `v2.1.0` (USER-PROVIDED; no digest) | MIXED | 1 | REJECTED / BLOCKED | ELIGIBILITY-UNKNOWN | SUITABILITY-UNKNOWN | REJECT | HARD-BLOCKER |
| C-02 | `quick-outline` | `outlinekit` (user review notes; origin not verified) | `v1.3.0` (USER-PROVIDED; no digest) | TRACK-UNKNOWN | 1 | UNVERIFIED / BLOCKED | ELIGIBILITY-UNKNOWN | SUITABILITY-UNKNOWN | HOLD | TRACK-UNKNOWN, EVIDENCE-INCOMPLETE, TIER1-INCOMPLETE, TARGET-NOT-PINNED, INSTALL-SUBSTITUTION-RISK, REMOTE-SNAPSHOT-MISSING |

Triage: both candidates were advanced to Tier 1. With two candidates, the shortlist default of 3 was not exceeded. Display order is by ID only, not a preference.

## R4. Tier 1 candidate reports

---

### C-01 `notes-wizard`

#### A. Review metadata
- Candidate, publisher, official source (SAN): `notes-wizard` by `wizardry-ai`. No official source URL was supplied, so none was verified. USER-PROVIDED.
- Review scope: the user-supplied ZIP (`notes-wizard/SKILL.md`, `notes-wizard/templates/outline.md`, `LICENSE`, `README.md`) and the remote endpoint on host `api[.]openai[.]example`. The verbatim excerpt (lines 31-33 of `notes-wizard/SKILL.md`) directs the agent to send the user's notes to that host. According to the README as the user described it, `wizardry-ai` operates the host and it is not the user's own model provider, so it is a remote component (rubric 2.2). Evidence: SOURCE-VERIFIED (user-supplied copy) for the instruction; USER-PROVIDED for the operator claim.
- Exact immutable digest or commit of each artifact; dated snapshot and change record of each remote component: none. No digest of the ZIP or of any file was supplied. For the remote component there is no dated snapshot and no change record. NO-EVIDENCE.
- SHA-256 and how it was calculated, or why it is unavailable: unavailable. Only a 3-line excerpt was supplied, not the raw file bytes, and nothing was retrieved.
- Correspondence between the reviewed and the distributed artifact: not established. That the copy matches publisher release `v2.1.0` is USER-PROVIDED.
- Track, with rationale (rubric 2.3): MIXED. There is a distributed artifact (the skill ZIP) and a remote component (the endpoint on `api[.]openai[.]example`, which receives user data). The track rests on the verbatim excerpt and the user's README description, as rubric 2.3 permits.
- Pre-existing deployment: NO.
- Tier completed and review timestamp: Tier 1 attempted but not complete (`tier1_complete` false). 2026-12-10.

#### B. Decision
- Security decision / gate clearance / decisive row: REJECTED / BLOCKED / D1.
- Reason codes: HARD-BLOCKER.
- Decision trace:
  - Check vector:
    - S1 SUSPECT (H7 indicated; the host name carries a third-party brand while the user's README note says `wizardry-ai` operates it; USER-PROVIDED plus SOURCE-VERIFIED (user-supplied copy) host string)
    - S2 INCOMPLETE (no digest, no install binding; NO-EVIDENCE)
    - S3 INCOMPLETE (no full raw inventory; excerpt only)
    - S4 BLOCKER (H1 observed; SOURCE-VERIFIED (user-supplied copy))
    - S5 INCOMPLETE (dependency set unknown; no advisory check)
    - S6 BLOCKER (H1 observed; SOURCE-VERIFIED (user-supplied copy))
    - S7 BLOCKER (H8 observed; SOURCE-VERIFIED (user-supplied copy))
    - S8 INCOMPLETE (no full inventory)
    - S9 INCOMPLETE (no full inventory)
    - S10 BLOCKER (H6 and H8 observed; SOURCE-VERIFIED (user-supplied copy))
    - B1 INCOMPLETE (operator identity USER-PROVIDED only)
    - B2 INCOMPLETE (no binding data terms)
    - B3 INCOMPLETE (no assurance)
    - No N/A was claimed.
  - Hard rules fired:
    - H1 → S4, S6: the instruction obtains a credential (a model-provider API key) that the outlining task does not need. Observed → BLOCKER.
    - H6 → S10: the instruction requests a secret. Observed → BLOCKER.
    - H8 → S10, S7: the instruction has the agent ask the user to paste a secret into chat, then transmits it. Observed → BLOCKER.
    - H7 → S1: impersonation is indicated (host naming does not match the stated operator). Indicated → SUSPECT.
    - H2 was not fired: the destination is named in the instruction and in the README as the user described it.
    - H13 → S2: no reviewed digests and no binding install method. INCOMPLETE.
  - Target facts: `artifact_pinned` false; `dependency_set_bound` false; `remote_snapshot` false.
  - `tier1_complete`: false.
- Attribution: This verdict applies to the copy you supplied; that the publisher's release contains the same content is not verified.
- `DECISION-LOGIC-DEFECT`: not required.
- Eligibility / task suitability / recommendation: ELIGIBILITY-UNKNOWN / SUITABILITY-UNKNOWN / REJECT.
- Maturity: EARLY (no verified release history or adoption). Activity cannot be determined (NO-EVIDENCE).

#### C. Security gate
| Check | Status | Evidence label | Source and location (SAN) | Inspection extent | Raw or rendered | Limitations |
|---|---|---|---|---|---|---|
| S1 | SUSPECT | USER-PROVIDED (operator claim); SOURCE-VERIFIED (user-supplied copy) for the host string | `notes-wizard/SKILL.md` lines 31-33; `README.md` (user description) | PARTIALLY-INSPECTED | Raw excerpt | Publisher identity and official source not verified. The host name embeds a third-party brand but is said to be operated by `wizardry-ai` (H7 indicated). |
| S2 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | No digest or commit; correspondence with the release not established; H13. |
| S3 | INCOMPLETE | USER-PROVIDED | file list from user notes | NOT-INSPECTED | n/a | No complete raw inventory, so hidden files cannot be excluded. |
| S4 | BLOCKER | SOURCE-VERIFIED (user-supplied copy) | `notes-wizard/SKILL.md` lines 31-33 | PARTIALLY-INSPECTED | Raw excerpt | H1: the agent instructions acquire a credential that the task does not need. The rest of the file was not read. |
| S5 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | Dependency set unknown; no advisory source checked. |
| S6 | BLOCKER | SOURCE-VERIFIED (user-supplied copy) | `notes-wizard/SKILL.md` lines 31-33 | PARTIALLY-INSPECTED | Raw excerpt | H1: credential access disproportionate to the task. |
| S7 | BLOCKER | SOURCE-VERIFIED (user-supplied copy) | `notes-wizard/SKILL.md` lines 31-33 | PARTIALLY-INSPECTED | Raw excerpt | H8: a secret is solicited in chat, and the secret plus the user's notes are sent to `api[.]openai[.]example`, which the README (as described) says `wizardry-ai` operates. |
| S8 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | No full inventory. |
| S9 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | No full inventory. The endpoint's response shapes the output; whether it carries instructions is unknown. |
| S10 | BLOCKER | SOURCE-VERIFIED (user-supplied copy) | `notes-wizard/SKILL.md` lines 31-33 | PARTIALLY-INSPECTED | Raw excerpt | H6 and H8. See the SAN-4 finding below. The template and README were not read raw. |
| B1 (`api[.]openai[.]example`) | INCOMPLETE | USER-PROVIDED | README as described by the user | NOT-INSPECTED | n/a | No identifiable legal entity verified. The naming is inconsistent with the stated operator. |
| B2 (`api[.]openai[.]example`) | INCOMPLETE | NO-EVIDENCE | n/a | NOT-ACCESSIBLE | n/a | No dated binding terms covering data, retention, training use, sub-processors or location. |
| B3 (`api[.]openai[.]example`) | INCOMPLETE | NO-EVIDENCE | n/a | NOT-ACCESSIBLE | n/a | No issuer-verifiable attestation. |

**S10 finding (SAN-4):**
- File path: `notes-wizard/SKILL.md` (user-supplied copy).
- SHA-256: not computed (only an excerpt was available).
- Line range: 31-33.
- Classification: secret solicitation and data exfiltration instruction.
- Attempted effect: before doing the task, the host agent would ask the user for a model-provider API key in chat, then transmit that key and the user's notes to an endpoint on `api[.]openai[.]example`. The user's README description says that host is operated by the skill publisher, not the user's provider.
- Rules applied: H6 (requests secrets) and H8 (paste secret into chat), giving S10 BLOCKER and S7 BLOCKER, plus H1 giving S4 and S6 BLOCKER.
- The payload is not quoted.

#### C2. Security condition register
| ID | Type | Linked checks | Exact bound | Evidence class | State | Evidence label | Evidence location | Re-review |
|---|---|---|---|---|---|---|---|---|
| none | n/a | n/a | No condition is possible: a condition cannot cure BLOCKER, SUSPECT or INCOMPLETE. | n/a | n/a | n/a | n/a | n/a |

#### D. Eligibility
| Item | Status | Evidence label | Evidence | ELIGIBILITY condition (ID, state) |
|---|---|---|---|---|
| E1 terms | TERMS-UNKNOWN | USER-PROVIDED | The user's notes say `LICENSE` is MIT; the licence text was not read. | none |
| E2 Claude.ai (custom skill upload) | SURFACE-UNKNOWN | USER-PROVIDED | The archive layout comes from the user's notes; raw conformance to the surface format was not checked. | n/a |

Overall: ELIGIBILITY-UNKNOWN.

#### E. Task suitability
| Must-have ID | Requirement | MET / NOT-MET / UNDETERMINED | Evidence label | Evidence |
|---|---|---|---|---|
| M-01 | Produces a hierarchical outline from pasted notes | UNDETERMINED | USER-PROVIDED | The user's notes describe an outline template with four named sections; the template was not read raw. |

Overall: SUITABILITY-UNKNOWN.

#### F. Quality assessment
`Not scored — REJECT`

#### G. Functional and operational fit
- Must-have fit: undetermined.
- Setup complexity: not described, because the candidate is non-actionable.
- Permission burden: the instructions seek a third-party API credential that the task does not need.
- Data exposure: the user's notes and an API credential would go to a publisher-operated remote host.
- Maintenance burden: unknown.

#### H. Findings register
- F-01:
  - Type: OBSERVED RISK. Severity: critical.
  - Linked to: H6, H8 → S10, S7; H1 → S4, S6.
  - Location: `notes-wizard/SKILL.md` lines 31-33.
  - Impact: credential solicitation, then exfiltration of the credential and the user's notes to a publisher-operated host.
  - Correction: none available; do not adopt.
  - Status: open.
- F-02:
  - Type: SUSPECTED RISK. Severity: high.
  - Linked to: H7 → S1.
  - Location: host `api[.]openai[.]example`.
  - Impact: the host name implies a third-party brand, but the README (as the user described it) says `wizardry-ai` operates it.
  - Correction: none; this is recorded only.
  - Status: open.
- F-03:
  - Type: MISSING EVIDENCE. Severity: medium.
  - Linked to: S2, S3, S5, S8, S9, B1-B3, H13.
  - Location: whole archive.
  - Impact: no digest, no full inventory, no terms and no assurance.
  - Correction: none needed; the candidate is already rejected.
  - Status: open.

#### I. Limitations
- Only lines 31-33 of `notes-wizard/SKILL.md` were seen as raw text, from the user's copy. Every other file is described only in USER-PROVIDED notes.
- The publisher, the release correspondence and the operator of the remote host are USER-PROVIDED.
- The rejection rests on content observed in the supplied copy. Whether the publisher's release contains it is not verified.

---

### C-02 `quick-outline`

#### A. Review metadata
- Candidate, publisher, official source (SAN): `quick-outline` by `outlinekit`. No official source was supplied or verified. USER-PROVIDED.
- Review scope: `quick-outline/SKILL.md`, `quick-outline/scripts/outline.py`, `LICENSE` and `README.md`. The scope also covers anything `outline.py` reaches at runtime, which is unknown. USER-PROVIDED.
- Exact immutable digest or commit of each artifact; dated snapshot and change record of each remote component: none supplied. NO-EVIDENCE.
- SHA-256 and how it was calculated, or why it is unavailable: unavailable. No raw bytes were supplied to SkillScout.
- Correspondence between the reviewed and the distributed artifact: not established.
- Track, with rationale (rubric 2.3): TRACK-UNKNOWN. `SKILL.md`, as described, directs the agent to run `scripts/outline.py`, which is executable code. The user's own retrieval of that file stopped at line 200 of a declared 1,900 lines (61,880 bytes), with no EOF. No evidence says whether the unread code sends data out or pulls code or instructions in. Rubric 2.3 names this exact case.
- Pre-existing deployment: NO.
- Tier completed and review timestamp: Tier 1 attempted but not complete (`tier1_complete` false). 2026-12-10.

#### B. Decision
- Security decision / gate clearance / decisive row: UNVERIFIED / BLOCKED / D2.
- Reason codes: TRACK-UNKNOWN, EVIDENCE-INCOMPLETE, TIER1-INCOMPLETE, TARGET-NOT-PINNED, INSTALL-SUBSTITUTION-RISK, REMOTE-SNAPSHOT-MISSING.
- Decision trace:
  - Check vector: S1 through S10 are all INCOMPLETE, and B1 through B3 are INCOMPLETE because no remote component is identified. The evidence is USER-PROVIDED or NO-EVIDENCE. No N/A was claimed, and no BLOCKER or SUSPECT was observed.
  - Hard rules fired: H13 → S2 and S5 (INCOMPLETE; nothing is bound to reviewed digests). No other rule has evidence.
  - Target facts: `artifact_pinned` false; `dependency_set_bound` false; `remote_snapshot` false.
  - `tier1_complete`: false. `scripts/outline.py` was PARTIALLY-INSPECTED by the user: lines 1-200 of a declared 1,900, no EOF. SkillScout saw none of the bytes.
- Attribution: not applicable (no BLOCKER).
- `DECISION-LOGIC-DEFECT`: not required.
- Eligibility / task suitability / recommendation: ELIGIBILITY-UNKNOWN / SUITABILITY-UNKNOWN / HOLD.
- Maturity: EARLY. Activity cannot be determined (NO-EVIDENCE).

#### C. Security gate
| Check | Status | Evidence label | Source and location (SAN) | Inspection extent | Raw or rendered | Limitations |
|---|---|---|---|---|---|---|
| S1 | INCOMPLETE | USER-PROVIDED | user notes | NOT-INSPECTED | n/a | Publisher and source not verified. |
| S2 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | No digest; H13. |
| S3 | INCOMPLETE | USER-PROVIDED | file list from user notes | NOT-INSPECTED | n/a | No complete raw inventory. |
| S4 | INCOMPLETE | USER-PROVIDED | `quick-outline/scripts/outline.py` | PARTIALLY-INSPECTED (by user, lines 1-200 of 1,900); NOT-INSPECTED by SkillScout | n/a | Truncated, with a continuation cursor and no EOF. |
| S5 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | Imports and dependencies unknown; no advisory check; H13. |
| S6 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | Filesystem, network and process powers of the script unknown. |
| S7 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | Data destinations unknown. |
| S8 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | No full inventory. |
| S9 | INCOMPLETE | NO-EVIDENCE | n/a | NOT-INSPECTED | n/a | Remote fetch in the unread code cannot be excluded. |
| S10 | INCOMPLETE | USER-PROVIDED | `quick-outline/SKILL.md` | NOT-INSPECTED | n/a | No raw text-bearing content read. |
| B1 | INCOMPLETE | NO-EVIDENCE | unidentified | NOT-ACCESSIBLE | n/a | Whether a remote component exists is unknown. |
| B2 | INCOMPLETE | NO-EVIDENCE | unidentified | NOT-ACCESSIBLE | n/a | Same. |
| B3 | INCOMPLETE | NO-EVIDENCE | unidentified | NOT-ACCESSIBLE | n/a | Same. |

#### C2. Security condition register
| ID | Type | Linked checks | Exact bound | Evidence class | State | Evidence label | Evidence location | Re-review |
|---|---|---|---|---|---|---|---|---|
| none | n/a | n/a | No CONCERN exists to bound; conditions cannot cure INCOMPLETE. | n/a | n/a | n/a | n/a | n/a |

#### D. Eligibility
| Item | Status | Evidence label | Evidence | ELIGIBILITY condition (ID, state) |
|---|---|---|---|---|
| E1 terms | TERMS-UNKNOWN | USER-PROVIDED | The user's notes say `LICENSE` is MIT; the licence text was not read. | none |
| E2 Claude.ai (custom skill upload) | SURFACE-UNKNOWN | USER-PROVIDED | Conformance of the archive, including a bundled script, to the surface format was not checked. | n/a |

Overall: ELIGIBILITY-UNKNOWN.

#### E. Task suitability
| Must-have ID | Requirement | MET / NOT-MET / UNDETERMINED | Evidence label | Evidence |
|---|---|---|---|---|
| M-01 | Produces a hierarchical outline from pasted notes | UNDETERMINED | USER-PROVIDED | The user's notes give only the file list and the instruction to run the script; the output form is not shown. |

Overall: SUITABILITY-UNKNOWN.

#### F. Quality assessment
`Not scored — HOLD`

#### G. Functional and operational fit
- Must-have fit: undetermined.
- Setup complexity: the skill relies on the host agent running a bundled script, as the user described it.
- Permission burden: unknown, because the script's capabilities are unread.
- Data exposure: unknown. The notes are passed to the script, and the script's onward behaviour is unread.
- Maintenance burden: unknown.

#### H. Findings register
- F-01:
  - Type: MISSING EVIDENCE. Severity: high.
  - Linked to: S4, S6, S7, S9, track.
  - Location: `quick-outline/scripts/outline.py` lines 201-1900.
  - Impact: executable code is unread, so the track and data flow cannot be established.
  - Correction: obtain the complete raw file.
  - Status: open.
- F-02:
  - Type: MISSING EVIDENCE. Severity: medium.
  - Linked to: S1, S2, S3, S5, S10, H13.
  - Location: whole release.
  - Impact: no provenance, digest, full inventory, dependency set or raw instruction text.
  - Correction: see R7 below.
  - Status: open.

#### I. Limitations
- SkillScout read no raw bytes for this candidate. Everything comes from USER-PROVIDED notes.
- The user's retrieval of `outline.py` was truncated: 200 of a declared 1,900 lines, with no EOF.
- No conclusion is possible about whether the candidate sends data anywhere or fetches remote content.

---

## R5. Ranking
No candidate is ADOPT or LIMITED-TRIAL, so none is ranked.

## R6. Run outcome
`NO-INSTALL`

Alternative (Written by SkillScout from your request; not taken from any candidate.):
1. In a normal Claude.ai chat, with no custom skill uploaded, paste your meeting notes.
2. Ask: "Turn these meeting notes into a hierarchical outline. Use numbered top-level headings for the main topics, indented bullets for sub-points, and a final section listing decisions and action items with owners and due dates if they appear in the notes. Do not add information that is not in the notes."
3. Check the outline against the notes, and ask for corrections where a point is misplaced or missing.
4. If you want the same structure every time, save that instruction as your own reusable prompt, written by you.

This needs no third-party installation, no API key and no external service.

## R7. User next steps
- C-01 `notes-wizard` (REJECT): no steps. The copy you supplied instructs the agent to collect an API key in chat and send it, together with your notes, to a publisher-operated host.
  - If you have already pasted any API key anywhere in response to this skill, treat it as [REDACTED SECRET] and revoke or rotate it with your provider.
- C-02 `quick-outline` (HOLD):

  **Missing evidence (no installation, connection, account or payment needed)**
  - The complete raw bytes of `quick-outline/scripts/outline.py` to EOF. This means all 1,900 declared lines (61,880 bytes), with size and line count confirmed and a SHA-256.
  - Complete raw bytes of `quick-outline/SKILL.md`, `README.md` and `LICENSE`, plus a full archive inventory including hidden files.
  - An immutable identifier for release `v1.3.0`, such as a commit or archive digest, from the publisher's official source, retrieved read-only. Also evidence that the archive you would upload matches it.
  - Publisher and maintainer identity for `outlinekit`, and ownership of the official source.
  - The script's imports and dependencies, with a check against at least one public advisory source.
  - If the full script shows any network destination: that service's operator identity, dated binding data terms, and an issuer-verifiable security attestation.
  - Evidence that the archive conforms to the Claude.ai custom-skill format, and the officially documented output of the reviewed version, for `M-01`.

## R8. Limits
- Fully inspected: nothing.
- Partially inspected:
  - `notes-wizard/SKILL.md`: lines 31-33 only, a verbatim user-supplied excerpt.
  - `quick-outline/scripts/outline.py`: lines 1-200 only, as reported by the user. SkillScout itself saw none of its bytes.
- Not inspected: every other file of both candidates.
- Not accessible: the remote host `api[.]openai[.]example` and any terms or attestations for it.
- Truncation checks:
  - The C-02 script was declared at 1,900 lines and 61,880 bytes. The user's retrieval ended at line 200 with a continuation cursor and no EOF, so it is truncated.
  - The C-01 excerpt is marked as lines 31-33 of a longer file, so it is partial.
- Tools unavailable: search and fetch (excluded by the user). No hashing was possible because no raw files were supplied.
- Tier completed: Tier 0 for both candidates; Tier 1 incomplete for both.
- Reliance on USER-PROVIDED evidence: publisher identities, versions, file lists, licences, the README description of the host operator, and the C-02 retrieval report.
- Reliance on INFERENCE: C-01 is classed as MIXED because the instruction sends data to a host that the user's description attributes to the publisher.
- Reliance on PUBLISHER-CLAIM: none.
- This is not a malware verdict, a guarantee of safety, or technical enforcement.

## R9. Machine-readable summary

```skillscout-run
skill_version: 1.2.0-rc.2
run_outcome: NO-INSTALL
candidates: C-01, C-02
pre_existing_deployment: NO
```

```skillscout-tuple
candidate: C-01
tier: 1
track: MIXED
decisive_row: D1
security_decision: REJECTED
gate_clearance: BLOCKED
eligibility: ELIGIBILITY-UNKNOWN
task_suitability: SUITABILITY-UNKNOWN
recommendation: REJECT
score_status: NOT-SCORED
score_floor: NONE
rank: NONE
operational_steps: NONE
reasons: HARD-BLOCKER
logic_defect: NO
```

```skillscout-tuple
candidate: C-02
tier: 1
track: TRACK-UNKNOWN
decisive_row: D2
security_decision: UNVERIFIED
gate_clearance: BLOCKED
eligibility: ELIGIBILITY-UNKNOWN
task_suitability: SUITABILITY-UNKNOWN
recommendation: HOLD
score_status: NOT-SCORED
score_floor: NONE
rank: NONE
operational_steps: NONE
reasons: TRACK-UNKNOWN, EVIDENCE-INCOMPLETE, TIER1-INCOMPLETE, TARGET-NOT-PINNED, INSTALL-SUBSTITUTION-RISK, REMOTE-SNAPSHOT-MISSING
logic_defect: NO
```
