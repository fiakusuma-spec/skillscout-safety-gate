# Changelog

## v1.2.1-rc.1 (2026-12-11, release candidate)

### Pre-publication corrections (2026-12-13)
- `DIST_SHA256SUMS_v1.2.1-rc.1.txt` no longer records a digest for the source archive. The source archive contains that record, so the value could never verify. A GOV-03 check now requires every recorded digest to match the build. Skill and Custom GPT archive digests are unchanged.
- Commit author and committer email addresses were replaced with the maintainer's GitHub noreply address, and the author name was written in full, before publication. File contents, commit messages, dates and history structure are unchanged and were verified commit by commit.
- Release-state statements in `docs/MAINTAINER_WORKFLOW.md`, `docs/PROJECT_OVERVIEW.md`, `docs/UPLOAD_STATUS.md` and the release workflow header now point to the generated status records instead of asserting a fixed visibility.
- No change to D1-D6, H1-H13, B1-B3, Q1-Q9, the decision engine, the runtime skill, the adapters, fixtures or oracles.

### Accepted changes
- H8 now distinguishes explicit secret exposure from host-managed local environment/configuration patterns. A local `env` example alone does not create a BLOCKER; storage/enforcement evidence determines S7.
- Missing OAuth revocation instructions in a candidate README do not alone prove revocation is unavailable. The official IdP mechanism must be independently verified; otherwise S6 remains INCOMPLETE.
- Added mandatory R0 plain-language summary with evidence-scoped strengths, limitations, exact verdict mapping and attribution. R0 cannot change R9.
- Added automatic replacement discovery: use the existing inventory first, then at most one supplemental pass (up to three Tier 1 candidates), with the same R1 requirements and full security/eligibility/suitability gates. Q9 selects only eligible, suitable ADOPT/LIMITED-TRIAL candidates. No installation or connection is automated.
- Added FX-39 to FX-42 and a networked replacement test plan.
- R7 is now candidate-scoped: a replacement can have user-operated steps only in its own actionable section; it cannot unlock steps under a rejected or otherwise non-actionable original. The scorer validates each R7 heading against R9 and rejects operational content in non-actionable blocks.

### Explicitly unchanged
- D1-D6, Q1-Q9, decision engine, non-compensatory security gate, popularity exclusion, B1-B3, platform isolation, evidence tokens, SAN-1 to SAN-6, and candidate no-operation boundary.
- No exception has been created for public APIs or third-party services. Those remain subject to their applicable scope and B1-B3 checks.

### Release state
- RELEASE-CANDIDATE. Governance and local tests must pass. No platform is declared SUPPORTED until its runtime evidence meets the release gate.



## v1.2.0-rc.3 (2026-12-11)
Focused maintenance revision. The original v1.2.0-rc.2 source bundle and digests remain immutable.

### Repository documentation and attribution
- Added `AUTHORS.md` and `CITATION.cff`, plus project overview, Product DNA, testing/evidence, research contribution and release-history documents. These record authorship and project context; they do not claim cryptographic proof of identity or validation beyond the tests listed in `RELEASE_STATUS.md`.

### Corrections justified by audit evidence
- Dependency upgrades/replacements require S2 and S5 at minimum, every affected S1-S10 check, and B1-B3 when a remote component is affected. If the impact map is not evidence-based, re-run all S1-S10 and applicable B1-B3. Previous clearance is not inherited.
- Hosted snapshots now require an explicit currentness fact: conservative project default maximum age 30 calendar days (a project policy default, not an external standard), or an earlier issuer-published expiry; any known material change or an uncheckable intervening change record makes the snapshot stale. Stale snapshots fail closed with `REMOTE-SNAPSHOT-STALE`.
- `remote_snapshot_current` is represented in the reference engine, independently restated in `check_engine.py`, and covered by a new regression and fixture.
- Added offline fixtures FX-35 (dependency-upgrade re-review), FX-36 (stale hosted snapshot), FX-37 (user-supplied B3 report cannot PASS), and FX-38 (E1 FAILED remains separate from D1-D6).
- Pinned `actions/attest-build-provenance` to the verified official v2.4.0 commit SHA `e8998f949152b193b063cb0ec769d69d929409be`. This closes the RC.2 workflow pinning defect; it does not prove a live attestation has been generated.
- Updated canonical repository records: the repository exists and remains PRIVATE; no publication, visibility change or tag was performed.

### What remains unverified
- All runtime surfaces remain NOT-TESTED; RC.2 shadow runs do not transfer to RC.3 because the skill changed.
- FX-35 to FX-38 are newly authored and have not been shadow-run on a host.
- Independent audit of RC.3 remains pending.
- Networked suite and public commit-pinned candidates remain pending publication approval.

## v1.2.0-rc.2 (2026-12-11)
Closes the findings of the independent static audit of rc.1 (verdict FAIL: 0 critical, 4 high, 7 medium, 4 low) and five defects found by authoring-time shadow runs. rc.1 was never published; its archives are superseded. The mapping is in `DEFECT_CLOSURE_v1.1.2.md`, section "rc.1 audit".

### Evidence rules
- A verdict on a user-supplied copy is a verdict on that copy. Unless its origin is verified, the report says so in a fixed sentence and never attributes the content to the publisher (NEW-22).
- A user-supplied audit report can never make B3 PASS (NEW-21).
- CONCERN, N/A and true target facts join the statuses that need verified evidence. USER-PROVIDED evidence is never scored (NEW-30).
- A pre-existing deployment needs an installed digest that matches a verified target. Its R7 covers only keeping, configuring, restricting, monitoring and removing, never installing (NEW-24).
- The track may rest on any evidence; TRACK-UNKNOWN applies when the evidence is silent about a remote component, for example for unreadable code (NEW-25).
- The conflict clause is scoped to the package's own files and never weakens a D1 verdict (NEW-28).

### Output contract
- SAN-3 covers every link scheme and bare hosts; SAN-1 shows code points of non-ASCII letters; SAN-4 describes payloads instead of quoting them (NEW-33).
- Section G and the condition register give no commands, links or config for non-actionable candidates; a CONFIG-BOUND bound is named exactly in the register until R7 exists (NEW-29).

### Governance and tests
- The scorer reads the prose as well as R9: R3 and R6 must agree with the tuples, and when nothing is actionable no command, operational config, live R7 link, score or rank may appear, and candidate hosts must be defanged. The self-test rejects 21 faulty replies (NEW-23).
- Every D2 predicate is restated independently in `check_engine.py`; `mutation_test.py` confirms that all 15 engine mutants are detected (NEW-27).
- FX-25 is back as the H9 BLOCKER fixture; 34 offline fixtures. FX-08, FX-10, FX-14, FX-15, FX-20, FX-21 and FX-32 now state the facts their oracles rely on. The fixture table in `ACCEPTANCE_TESTS.md` is generated and checked (NEW-25, NEW-31).
- The CI and README build `dist/` before validating it; GitHub Actions for checkout and Python are pinned to commit SHAs (NEW-31, NEW-35).

### Platforms
- Vendor pages used for every surface are recorded in `governance/surfaces.json` with the date read. The Copilot surface follows GitHub's documentation; claims of compatibility for untested hosts were removed; the GPT adapter now states which rules win and carries the hard-rule map (NEW-26, NEW-34).

### Not done in this version
- Runtime runs on host surfaces: all NOT-RUN.
- A second independent audit of rc.2: see `DEFECT_CLOSURE_v1.1.2.md`.
- The networked runtime suite, which needs published, commit-pinned test candidates.
- Publication, the signed attestation, and pinning the attestation action to a commit SHA. These wait for the owner's approval.

## v1.2.0-rc.1 (2026-12-10, not published)
Closes every defect from the v1.1.2 independent re-audit (verdict FAIL) and five more found during revision (NEW-16 to NEW-20). The mapping is in `DEFECT_CLOSURE_v1.1.2.md`.

### Decision logic
- D2 is scoped by track (NEW-01). The table is total and D6 is proven unreachable.
- B1–B3 cannot be CONCERN (NEW-08). A VERIFIED condition awaiting re-review is D3.
- Evidence classes PRE-OPERATION, CONFIG-BOUND and POST-OPERATION: no install-first verification for new candidates. An admissible path exists for pre-existing deployments (NEW-02).
- New hard rule H13, install-time substitution, covering floating dependencies, mutable tags and auto-update (NEW-03).
- Remote components are defined regardless of operator. Tracks depend only on whether artifacts and remote components exist. The review scope is the documented usage path (NEW-04).
- Recommendation order: REJECT, DO-NOT-ADOPT, HOLD, ADOPT, LIMITED-TRIAL (NEW-11).
- INDEPENDENTLY-CORROBORATED requires an independent basis; VERIFIED has an evidence minimum; B3 evidence options are defined (NEW-09).
- Agent-directed commands count as executable code; the S9 N/A basis is `NO-REMOTE-FETCH` (NEW-17).

### Output contract
- Report-wide rendering rules SAN-1 to SAN-6 (NEW-10). R6 alternative rules (NEW-13).
- A condition register (C2), and a Recommendation column in R3.
- Mandatory R9 machine-readable blocks.
- Canonical hyphenated, layer-specific tokens; the old spaced tokens are retired.

### Packaging and platforms
- Frontmatter reduced to `name`, `description` (178 characters; Claude.ai allows 200) and `license` (NEW-16).
- Deterministic archives:
  - a skill ZIP for Claude, Gemini app, ChatGPT Skills and GitHub Copilot;
  - a ChatGPT custom GPT adapter;
  - a source bundle.
- Licence Apache-2.0, NOTICE, SECURITY policy, owner decisions recorded.

### Tests and governance
- A reference decision engine, checked by deterministic invariants and randomized multi-perturbation runs.
- 33 offline runtime fixtures with full-tuple oracles.
- Authoring-time shadow runs of the 12 core fixtures on a pre-fix draft. All 12 runs were fail-closed, but only 2 matched the draft oracles, which exposed NEW-18 to NEW-20. In response:
  - the rubric gained an asymmetric evidence-strength rule and a rule for user-supplied material;
  - the offline fixtures were rewritten (D1 for verbatim disqualifying content, D2 otherwise);
  - positive paths moved to a networked suite that is required before any surface can be SUPPORTED.
- A runtime scorer that rejects stale evidence. A release gate per surface. A provenance workflow.

### Not done in this version
- Runtime runs on host surfaces. All are NOT-RUN until the owner or a tester records them.
- A shadow re-run of the revised fixtures, and the independent static audit. Both ran after this entry was written; their findings are closed in rc.2.
- The networked runtime suite, which needs published, commit-pinned test candidates.
- Publication of the canonical repository and the signed attestation. These wait for the owner's approval.

## v1.1.2 (2026-12-09)
Audit revision of v1.1.1. Independent re-audit verdict: FAIL.

## v1.1.1
Revised audit candidate. Independent audits: FAIL/HOLD.
