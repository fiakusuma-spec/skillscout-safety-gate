# GitHub Copilot instructions for SkillScout

Read the repository-root `AGENTS.md` before planning or editing. It contains the project invariants and safe change protocol and takes precedence over convenience-driven refactoring.

For this repository:
- Default to audit-only when asked to inspect, review, diagnose, or find bugs. Do not edit until the task explicitly asks for implementation.
- Preserve the approved SkillScout design and all protected security invariants in `AGENTS.md`.
- Never weaken a security rule, decision state, evidence requirement, or release gate to make a test pass.
- Never execute candidate code, installers, binaries, scripts, package hooks, or MCP servers.
- Never access or expose secrets or perform installation, connection, authorization, publication, deletion, or account changes.
- Make changes only on a dedicated branch. Do not push to `main`, merge, tag, or publish a release.
- For each proposed fix, cite exact paths and evidence, explain regression risk, and add a regression test where applicable.
- Run only repository-owned, documented offline governance tests unless a networked test candidate has been explicitly approved and pinned.
- Keep platform runtime status honest. Local tests and shadow runs do not establish platform compatibility.
- Keep automatic replacement discovery bounded and recommendation-only. Apply the same security gate to every alternative and isolate R7 instructions by candidate.
- If the requested change conflicts with a protected invariant or the evidence is inconclusive, stop and report the conflict instead of improvising.
