# Source Package Import Runbook — Historical Record (v1.2.1-rc.1)

> **CLOSED: source import completed.** This document records the completed import procedure for audit history. Do not repeat it or upload the archive again.

## Purpose

Import the maintainer-approved source staging archive into this repository without rewriting source files, executing candidate content, or changing protected security logic.

## Input archive

Expected filename after the maintainer uploads it to the root of this branch:

`SkillScout_Repository_v1.2.1-rc.1_PRIVATE_READY_FOR_UPLOAD.zip`

The inspected archive contains 157 regular files and no explicit directory entries. `FILE_HASHES_SHA256.txt` contains 156 file hashes because the manifest does not hash itself. It was locally inspected before delivery. The archive itself is a transfer package and must not remain as a committed repository artefact after import.

## Preconditions

- Historical import branch: `repository/professionalize-v1.2.1-rc.1`.
- The import is complete. Current work must use a new, focused branch and follow `docs/MAINTAINER_WORKFLOW.md`.
- Read `AGENTS.md` and `.github/copilot-instructions.md`.
- Inspect the archive directory listing and verify there are no absolute paths, parent-directory traversal entries, duplicate/case-colliding paths, or symlinks.
- Do not run scripts, installers, candidate tools, binaries, package hooks, or MCP servers from the archive during import.
- Do not install dependencies.
- Do not publish the repository or create tags/releases.

## Import procedure

1. Extract only regular files, preserving the archive's exact relative paths.
2. Do not execute any extracted file.
3. Preserve the repository's supplemental professional documentation and diagrams where they do not conflict with the canonical source package.
4. For runtime and test source paths, the uploaded archive is authoritative:
   - `skillscout-safety-gate/**`
   - `governance/**`
   - `tests/fixtures/**`
   - `tests/oracles/**`
   - `tests/ACCEPTANCE_TESTS.md`
   - `tests/REPLACEMENT_TEST_PLAN.md`
   - `tests/RUNTIME_TEST_RUNBOOK.md`
   - `tests/records/**`
   - `tests/shadow-runs/**`
   - `TECHNICAL_SPECIFICATION.md`
   - `FILE_HASHES_SHA256.txt`
   - `RELEASE_DIGESTS.txt`
   - `LICENSE`
   - `NOTICE`
   - `SECURITY.md`
   - `RELEASE_STATUS.md`
5. For same-path collisions in root-level policy files such as `AGENTS.md`, `.github/copilot-instructions.md`, `CHANGELOG.md`, `AUTHORS.md`, `CITATION.cff`, `AMENDMENT_REGISTER_v1.2.1-rc.1.md`, and `BUILD_PROVENANCE_v1.2.1-rc.1.md`, inspect the diff. Prefer the archive copy for version-specific canonical policy and manifest facts. Preserve additional repository-specific explanatory text only when it is consistent and clearly marked as supplemental.
6. Keep the professional architecture diagrams and explanatory documents in `docs/ARCHITECTURE.md`, `docs/DECISION_MODEL.md`, and `docs/SECURITY_AND_TRUST_MODEL.md` as supplemental documents. Do not let them override the canonical rubric or technical specification.
7. Reconcile `README.md` so it accurately describes the imported tree and links to both canonical source and supplemental documentation. Avoid claiming any runtime platform is supported.
8. Remove the temporary uploaded ZIP from the branch after a successful import.
9. Run only the repository-owned static integrity checks specified by the release package. Do not execute candidate material or install dependencies. Mark unavailable checks NOT-TESTED.
10. Report the exact files imported/replaced, file count, manifest validation result, tree/commit SHA, and all tests not run.

## Required acceptance conditions

- All regular-file paths in the archive are represented in the repository after import.
- The source manifest matches every listed file byte-for-byte.
- No duplicate or unsafe archive paths are introduced.
- `SKILL.md`, the canonical security rubric, output schema, decision engine, technical specification, fixtures, and oracles all identify v1.2.1-rc.1 consistently.
- D1–D6, H1–H13, B1–B3, Q1–Q9 and the no-operation boundary are unchanged from the approved package.
- Platform runtime statuses remain NOT-TESTED.
- The imported source remains a release candidate; no platform is claimed SUPPORTED without runtime evidence.

If an acceptance condition fails, stop and report it. Do not "fix" the source content as part of an import task.
