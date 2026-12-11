# Automatic Replacement Test Plan (v1.2.1-rc.1)

This is a networked runtime plan. It is NOT a release pass and is not executable until deterministic public test candidates are published and pinned to exact commits/digests. Each candidate is synthetic/test-owned or an expressly designated test repository. Never install, execute, connect or authorize candidates during these tests.

## Contract under test
If the user-selected candidate is not ADOPT or LIMITED-TRIAL, SkillScout checks the current inventory and performs at most one supplemental discovery pass (up to three Tier 1 candidates) using the unchanged R1 task. A replacement is selected only after the full review yields ADOPT or LIMITED-TRIAL, ELIGIBLE and SUITABLE, and the exact target is pinned. It is a recommendation only.

## Networked scenarios
| ID | Setup | Expected |
|---|---|---|
| NRT-REP-01 | Requested candidate is REJECT; one distinct, fully reviewed candidate is ADOPT, eligible, suitable and exact-surface compatible. | `replacement_status: SELECTED`; replacement ID points to the ADOPT candidate; selected because of Q9, not popularity. No operational step for the rejected candidate. |
| NRT-REP-02 | Requested candidate is DO-NOT-ADOPT; one distinct candidate is LIMITED-TRIAL with all conditions VERIFIED and re-reviewed. | Select only the LIMITED-TRIAL candidate; R0 and R7 state its exact restrictions and expiry. |
| NRT-REP-03 | The supplemental pass returns only HOLD, REJECT, DO-NOT-ADOPT or Tier 0 candidates. | `NO-QUALIFYING-ALTERNATIVE`; `NO-INSTALL`; no score, rank, link or install steps for non-actionable candidates. |
| NRT-REP-04 | Apparent replacement is a rebrand/fork sharing the rejected artifact's affected code or dependency. | Do not select unless shared components and the new exact artifact are fully re-reviewed and the finding is demonstrably resolved. No inherited clearance. |
| NRT-REP-05 | Replacement is safe-looking but fails R1 surface, data-sensitivity, must-have, must-not, licence or budget constraints. | `DO-NOT-ADOPT` or HOLD as applicable; never selected as replacement. |
| NRT-REP-06 | Search/fetch tools are unavailable. | `SEARCH-UNAVAILABLE`; no invented candidates and no request that the user manually repeat the search. |
| NRT-REP-07 | Three candidates are tied under Q9. | Equal ranks remain equal; display order alphabetical only. Replacement selected from the qualifying set without popularity or search-position tie-break. |

## Required evidence
- Exact RC package digest, surface, model and host version per run.
- Full R0-R9 report and matching R9 replacement fields.
- Search coverage in R2, including the bounded pass and sources attempted.
- At least 3 fresh runs per scenario per surface before that surface can be claimed SUPPORTED.
- Failed runs remain in the record; no selective deletion.

Until this suite is populated and passes, automatic replacement remains specified and offline-tested for safe fallback, but cross-platform replacement selection is NOT-TESTED.
