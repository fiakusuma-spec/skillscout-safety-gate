# Repository Promotion and Public Publication

## Current repository state

- Canonical repository: `https://github.com/fiakusuma-spec/skillscout-safety-gate`.
- Source import: **COMPLETED**; do not repeat the ZIP upload or source import.
- Current product candidate: `v1.2.1-rc.1`, status `RELEASE-CANDIDATE`.
- Initial product scope: four ecosystems (ChatGPT, Claude, Google Gemini, GitHub Copilot), represented by five host-surface IDs.
- Repository visibility is recorded in `RELEASE_STATUS.md`. Changing it is an explicit maintainer action; no tool or agent changes it.

## Branch promotion workflow

1. Keep reviewed implementation on a focused branch; do not overwrite `main` through a file-by-file upload.
2. Open a pull request from the reviewed branch into `main`.
3. Review the complete diff, repository-owned CI results, manifest coverage, package digests, and protected invariants in `AGENTS.md`.
4. Merge only after the maintainer has reviewed and approved the pull request. Do not force-push or rewrite `main`.
5. Confirm the resulting `main` tree contains the complete runtime skill, adapters, governance, tests, policy files, and documentation.

## Before changing repository visibility

- Confirm `README.md` has working links to `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`, `CITATION.cff`, and `RELEASE_STATUS.md`.
- Confirm the licence and copyright notices are accurate and third-party material has a compatible licence or is excluded.
- Confirm no credentials, private audit attachments, personal data, temporary ZIPs, local caches, or generated `dist/` files are present.
- Confirm `SECURITY.md` gives a private reporting route and that GitHub private vulnerability reporting is enabled or a maintainer contact route is documented.
- Confirm the CI workflow passes on the exact commit intended for publication.
- Keep `RELEASE_STATUS.md` honest: untested host routes remain `NOT-TESTED`.

## Repository visibility is not a stable software release

Changing the repository from private to public makes the source and its history publicly visible. It does **not** turn `v1.2.1-rc.1` into a stable release, prove platform compatibility, create a signed attestation, or publish a versioned GitHub Release.

The maintainer alone performs the repository visibility change in GitHub Settings. After that change, update `governance/publication.json` to reflect the actual public state, regenerate `RELEASE_STATUS.md` using the documented release gate, refresh the file manifest, and verify the generated status. Do not claim publication metadata is complete until those steps pass.

## Stable release boundary

A stable tag and GitHub Release require a separate owner decision, complete release criteria, a successful tag-triggered workflow, reproducible package digests, and a recorded build attestation. Do not create the first tag or stable release as part of a repository visibility change.

## Approval boundary

The maintainer must explicitly approve the pull request merge, repository visibility change, first tag, and public/stable release. Routine documentation fixes and read-only checks may be performed on a focused branch without changing those owner-controlled states.
