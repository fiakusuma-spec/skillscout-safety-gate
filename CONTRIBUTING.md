# Contributing to SkillScout & Safety Gate

Thank you for helping improve the project. Security and evidence integrity take priority over speed or feature count.

## Before proposing a change
- Read `AGENTS.md`, `README.md`, `RELEASE_STATUS.md`, `docs/PRODUCT_DNA.md`, and the relevant technical specification, rubric, schema, and tests.
- Open an issue or describe the defect with exact reproduction steps and evidence.
- Separate confirmed defects from preferences, assumptions, and platform-specific limitations.

## Change requirements
- Use a focused branch and a pull request. Do not commit directly to `main`.
- Preserve the non-compensatory security gate and the protected invariants in `AGENTS.md`.
- Include regression fixtures/oracles and governance checks for confirmed logic defects.
- Do not remove or weaken tests to obtain a passing result.
- Do not add dependencies without a documented need and maintainer approval.
- Do not execute candidate code, installers, binaries, scripts, or MCP servers.
- Do not include secrets, personal data, private audit material, or unlicensed third-party content.
- Report exact commands and results. Mark tests that were not run as NOT-RUN.

## Pull request checklist
- [ ] The change addresses a reproducible issue.
- [ ] Protected design invariants remain unchanged, or a maintainer-approved amendment is attached.
- [ ] Regression tests/fixtures are included where applicable.
- [ ] Relevant local governance checks were run and their raw results retained.
- [ ] No candidate code or untrusted installer was executed.
- [ ] No secrets or private data were introduced.
- [ ] Documentation, changelog, hashes, and release status are consistent.
- [ ] Runtime/platform claims are supported by actual records, not shadow runs.

The maintainer makes final decisions about scope, security semantics, versioning, and releases.
