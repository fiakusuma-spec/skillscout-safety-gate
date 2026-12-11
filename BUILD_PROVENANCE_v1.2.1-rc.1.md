# Build Provenance — v1.2.1-rc.1

- Version: 1.2.1-rc.1
- Status: RELEASE-CANDIDATE; not released.
- Baseline: v1.2.0-rc.3.
- Maintainer: Fia Dhatul Prima Kusuma.
- License: Apache-2.0.
- Decision engine: D1-D6 logic unchanged from v1.2.0-rc.3.
- Build method: deterministic governance/build_release.py; ZIP_STORED archives with fixed timestamps, sorted paths and normalized file modes.
- Build verification: python3 -I governance/build_release.py --verify.
- Governance checks: package validator, engine checker, mutation test, fixture regeneration check, runtime scorer self-test, and release gate.
- Candidate install/connection/execution: none.
- Platform runtime status: all five NOT-TESTED.
- Publication: pending owner approval; no tag or attestation issued.

Distribution SHA-256 values are recorded in DIST_SHA256SUMS_v1.2.1-rc.1.txt. Digests establish artifact integrity, not publisher identity.
