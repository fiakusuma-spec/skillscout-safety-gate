# Build Provenance — v1.2.1-rc.1

- Version: `1.2.1-rc.1`
- Status: RELEASE-CANDIDATE; not released.
- Baseline: v1.2.0-rc.3.
- Maintainer: Fia Dhatul Prima Kusuma.
- Licence: Apache-2.0.
- Decision engine: D1–D6 logic unchanged from v1.2.0-rc.3.
- Build method: deterministic `governance/build_release.py`; archives ZIP_STORED with fixed timestamps, sorted paths and normalized file modes.
- Build verification: `python3 -I governance/build_release.py --verify`.
- Governance: `validate_package.py`, `check_engine.py`, `mutation_test.py`, `fixture_source.py --check`, `score_runtime.py selftest`, and `release_gate.py --check`.
- Candidate install/connection/execution: none.
- Initial product scope: four ecosystems (ChatGPT, Claude, Google Gemini and GitHub Copilot), represented by five host surfaces because ChatGPT has separate Skills and Custom GPT routes.
- Platform runtime status: all five host surfaces NOT-TESTED.
- Publication: pending owner approval; no tag or attestation issued.

Distribution SHA-256 values are recorded in `DIST_SHA256SUMS_v1.2.1-rc.1.txt` alongside the delivery package. These digests establish artifact integrity only, not publisher identity.
