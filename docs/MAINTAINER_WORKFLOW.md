# Maintainer workflow

## Current phase
The repository represents `v1.2.1-rc.1`, a release candidate. The initial scope is four ecosystems (ChatGPT, Claude, Google Gemini and GitHub Copilot), represented by five host-surface IDs because ChatGPT has separate Skills and Custom GPT routes. All five host surfaces remain NOT-TESTED. No stable release has been issued. Repository visibility, tags and build attestation are recorded in `RELEASE_STATUS.md` and `governance/publication.json`.

## Recommended sequence
1. Preserve the current RC source and its checksums as an immutable baseline.
2. Create a dedicated working branch for repository hardening or a specific defect.
3. Ask Copilot for an audit-only report before permitting edits.
4. Reconcile each finding against the Product DNA, technical specification, rubric, output schema, engine, fixtures, and evidence.
5. Implement only confirmed defects in focused commits.
6. Add regression fixtures and run the documented offline governance suite.
7. Run actual platform tests and networked replacement tests on pinned candidates; retain raw records, including exact model label, reasoning/effort setting, thinking mode, host client, and relevant plan tier where visible.
8. Append formal model/effort observations to docs/MODEL_EFFORT_EVIDENCE.md. Update docs/USER_GUIDE.md only when current vendor documentation or repeated, comparable runtime observations justify a recommendation change.
9. Request independent review only for unresolved/high-impact changes or release-critical logic.
10. Review the complete diff and release gate as maintainer.
11. Authorize a tag/release only after all release criteria and publication checks are satisfied.

## Human approval boundaries
Copilot may propose and implement changes on a branch when explicitly tasked. It must not merge, push to the default branch, change repository visibility, create tags, publish releases, authorize integrations, install evaluated candidates, or access secrets. Those decisions remain with the maintainer.

## Evidence discipline
A passing offline test proves only the property that test covers. Shadow runs are not platform runtime tests. A platform is compatible only when its required runtime records satisfy `RELEASE_STATUS.md`. An independent audit is not the same as a local self-audit.


## User-guide maintenance boundary

- docs/USER_GUIDE.md is the single source for end-user model/effort recommendations and prompt starters.
- adapters/README.md remains focused on host packaging and installation; link to the User Guide rather than duplicating model advice or prompts.
- docs/MODEL_EFFORT_EVIDENCE.md is the append-only home for formal test observations. A test result may inform guidance, but one run cannot establish a provider-wide ranking.
- Keep vendor UI claims tied to dated official sources. If a setting is unavailable, record that fact instead of inferring it.
- User guidance must never change the runtime rubric, output schema, decision engine, fixture oracle, or release gate by implication.
