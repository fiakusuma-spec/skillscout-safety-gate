# Maintainer workflow

## Current phase
The repository represents `v1.2.1-rc.1`, a private release candidate. The initial scope is four ecosystems (ChatGPT, Claude, Google Gemini and GitHub Copilot), represented by five host-surface IDs because ChatGPT has separate Skills and Custom GPT routes. All five host surfaces remain NOT-TESTED. No stable release, public tag, or build attestation has been issued.

## Recommended sequence
1. Preserve the current RC source and its checksums as an immutable baseline.
2. Create a dedicated working branch for repository hardening or a specific defect.
3. Ask Copilot for an audit-only report before permitting edits.
4. Reconcile each finding against the Product DNA, technical specification, rubric, output schema, engine, fixtures, and evidence.
5. Implement only confirmed defects in focused commits.
6. Add regression fixtures and run the documented offline governance suite.
7. Run actual platform tests and networked replacement tests on pinned candidates; retain raw records.
8. Request independent review only for unresolved/high-impact changes or release-critical logic.
9. Review the complete diff and release gate as maintainer.
10. Authorize a tag/release only after all release criteria and publication checks are satisfied.

## Human approval boundaries
Copilot may propose and implement changes on a branch when explicitly tasked. It must not merge, push to the default branch, change repository visibility, create tags, publish releases, authorize integrations, install evaluated candidates, or access secrets. Those decisions remain with the maintainer.

## Evidence discipline
A passing offline test proves only the property that test covers. Shadow runs are not platform runtime tests. A platform is compatible only when its required runtime records satisfy `RELEASE_STATUS.md`. An independent audit is not the same as a local self-audit.
