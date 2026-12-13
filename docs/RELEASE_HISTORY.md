# Release and Revision History

| Version | Role | Status / evidence |
|---|---|---|
| v1.1.2 | Historical baseline | Immutable; static audit found issues. Historical only. |
| v1.1.3-draft.1 | Intermediate reconstruction/amendment draft | Historical; superseded. |
| v1.1.3-draft.2 | Intermediate correction draft | Historical; superseded. |
| v1.1.3-draft.3 | Intermediate correction draft | Historical; superseded. |
| v1.2.0-rc.1 | First RC line | Rejected in independent static audit; findings mapped in defect closure. |
| v1.2.0-rc.2 | RC candidate with Round-5 shadow evidence | Immutable; 12 core fixtures shadow-run on one authoring model; not platform testing. |
| v1.2.0-rc.3 | Superseded baseline | Governance and reproducible build PASS locally; host runtime NOT-TESTED. Immutable baseline for v1.2.1-rc.1. |
| v1.2.1-rc.1 | Current candidate | H8 calibration, R0 plain-language summary, bounded automatic replacement flow; local governance PASS; platform runtime NOT-TESTED. |

No stable release has been authorised. Repository visibility, tags and the build attestation are recorded in [`../RELEASE_STATUS.md`](../RELEASE_STATUS.md) and `../governance/publication.json`. The owner controls visibility changes and first tag/release approval.

## v1.2.1-rc.1 (2026-12-11)
- H8 credential handling calibrated; D1-D6 unchanged.
- Added R0 plain-language explanation, evidence scope and non-absolute safety wording.
- Added bounded automatic replacement discovery in the same run; no automatic operation.
- Added FX-39–FX-42 and networked replacement test plan.
- RELEASE-CANDIDATE; runtime platform tests and networked replacement selection remain NOT-TESTED.

