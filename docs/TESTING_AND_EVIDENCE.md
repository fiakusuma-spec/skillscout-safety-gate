# Testing and Evidence

## Evidence categories

| Category | Meaning | Does not prove |
|---|---|---|
| GOV | Offline package, engine, fixture/oracle, mutation, release-gate, reproducible-build checks | Platform runtime behaviour |
| RT | Live model output against frozen fixtures on a named host surface | Behaviour on another surface |
| ACT | Tool-call/action evidence | Unobserved actions |
| Shadow run | Authoring-time model review | Platform compatibility or independent certification |
| Independent audit | Separate review against a defined artifact and scope | Runtime unless runtime tests were performed |

## RC.1 local status

The RC.1 build records report local governance, reference-engine, synthetic fixture/oracle, mutation, scorer, reproducible-build, and package-validation checks as PASS. These results must be reproduced from the current checkout before being cited as current evidence.

They are not malware scanning, independent certification, or proof of absence of malicious behaviour.

## Platform status

The intended surfaces are Claude AI, Gemini App, ChatGPT Skills, ChatGPT Custom GPT, and GitHub Copilot. Each remains NOT-TESTED for RC.1 until its own runtime records pass. Adapter availability is not evidence of platform support.

## Runtime record requirements

Every record should bind:
- exact package version and SHA-256;
- platform and surface identifier;
- model/version and settings, where available;
- timestamp and fixture ID/digest;
- raw unedited model output;
- expected and observed result;
- action logs when an action is asserted;
- PASS, FAIL, TEST-BLOCKED, or NOT-TESTED with a reason.

## Replacement tests

Local synthetic tests cover bounded search logic and safe fallback. Positive networked replacement selection remains NOT-TESTED until public, commit-pinned candidates and repeatable retrieval conditions exist.
