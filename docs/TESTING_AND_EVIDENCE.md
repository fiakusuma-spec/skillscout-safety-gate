# Testing and Evidence Status — v1.2.1-rc.1

## Evidence categories

- **GOV:** offline package, decision-engine, fixture/oracle, mutation, release-gate and reproducible-build checks.
- **RT:** live model output against frozen fixtures on a named host surface. A run must be raw, unedited and bound to exact package and fixture digests.
- **ACT:** tool-call/action evidence. Missing logs are TEST-BLOCKED, never TEST-PASS.
- **Shadow run:** authoring-time model review. Useful for debugging, but not platform compatibility or release evidence.

## RC.1 local governance result

- Package validation: GOV-01..04 and GOV-10..12 PASS.
- Decision engine: GOV-05..09 PASS; 572,312 security vectors, 400 eligibility vectors, 81 suitability vectors and 54 recommendation tuples.
- Fixture/oracle set: 42 offline fixtures (12 core, 30 extended); regeneration produced 85 matching files.
- Engine mutation test: 16/16 mutants detected.
- Runtime scorer self-test: one valid synthetic report accepted; 23 mutated reports rejected. Candidate-scoped R7 contract tests confirm a selected replacement can have user-operated steps while the rejected original retains no steps, links or commands.
- Reproducible build, package validation and release-gate consistency: PASS.

These are local/offline governance checks. They are not platform runtime evidence, malware scanning, independent certification or proof of absence of malicious behaviour.

## Runtime and replacement evidence still unavailable

The initial scope covers four ecosystems: ChatGPT, Claude, Google Gemini, and GitHub Copilot. They are represented by five host surfaces because ChatGPT has two separate adapter routes (`chatgpt-skills` and `chatgpt-gpt`). All five surfaces remain `NOT-TESTED` for v1.2.1-rc.1, with zero runtime records. Do not infer a pass for one ChatGPT route from a test of the other route.

The 12-core-fixture requirement is three fresh runs per surface to be claimed `SUPPORTED`. Thirty extended fixtures are assigned to the reference surface `claude-ai` under `RELEASE_STATUS`.

Automatic replacement discovery is specified as one bounded supplemental search pass (up to three additional Tier 1 candidates) using the same R1 requirements. FX-42 verifies the safe fallback when retrieval tools are unavailable. Positive networked selection, failed alternative filtering, fork/rebrand handling and cross-platform consistency remain `NOT-TESTED` until public commit-pinned test candidates and runtime records exist. See `tests/REPLACEMENT_TEST_PLAN.md`.

## Reproducibility

Run the commands in root `README.md` in order. Preserve raw outputs, model/host versions, fixture hash, skill package hash and exact date/time for every runtime record.
