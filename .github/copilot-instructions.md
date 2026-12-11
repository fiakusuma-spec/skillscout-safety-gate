# GitHub Copilot instructions for SkillScout

Read repository-root AGENTS.md before planning or editing. It defines the protected invariants and safe change protocol.

- Default to audit-only when asked to inspect, review, diagnose, or find bugs. Do not edit unless implementation is explicitly requested.
- Preserve the approved product design. Do not change D1-D6, H1-H13, B1-B3, Q1-Q9, the non-compensatory gate, eligibility/task-fit separation, platform isolation, or no-operation boundary without reproducible evidence and maintainer approval.
- Never execute candidate skills, code, MCP servers, binaries, installers, package hooks, or untrusted scripts.
- Never access or reveal secrets or personal account data.
- Never install, authorize, connect, pay, publish, delete, or change account settings.
- Work on a dedicated branch. Do not push to main, merge, tag, or publish a release.
- For each proposed fix, provide exact paths, evidence, severity, minimal correction, regression risk, and tests.
- Do not weaken rules, delete failing tests, or convert NOT-TESTED into PASS to make CI green.
- Automatic replacement discovery must reuse the original task constraints, check the existing inventory first, perform at most one supplemental search pass, advance no more than three candidates, and run every candidate through the same full gates. Replacement is recommendation-only.
- R7 next steps must remain candidate-scoped. A qualifying replacement must not unlock operational steps for a rejected original.
