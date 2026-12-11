# Release Status — v1.2.1-rc.1

**Status: RELEASE-CANDIDATE. Not a stable release.**

## Scope

This release candidate includes H8 credential-handling calibration, R0 plain-language reporting, bounded same-run replacement discovery, and candidate-scoped R7 output. D1-D6 and Q1-Q9 decision logic remain unchanged from the approved baseline.

## Platform status

| Surface | Status |
|---|---|
| Claude AI | NOT-TESTED |
| Gemini App | NOT-TESTED |
| ChatGPT Skills | NOT-TESTED |
| ChatGPT Custom GPT | NOT-TESTED |
| GitHub Copilot | NOT-TESTED |

Adapter presence does not imply compatibility.

## Open verification items

- Independent audit of v1.2.1-rc.1.
- Runtime tests of H8, R0, R7 isolation, and automatic replacement on each claimed surface.
- Networked replacement tests with approved public candidates pinned to exact commits and artifact digests.
- Complete tool/action logs for tests that assert actions.
- Owner approval before repository visibility changes, first tag, or release publication.

Local governance PASS is not enough to promote this candidate to a stable release.
