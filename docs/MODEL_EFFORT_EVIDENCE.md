# Model and Effort Evidence Log

**Applies to:** SkillScout & Safety Gate v1.2.1-rc.1

This file is the canonical log for test-specific model/effort observations. End-user recommendations are maintained in [USER_GUIDE.md](USER_GUIDE.md). Platform compatibility and release status remain governed by root [RELEASE_STATUS.md](../RELEASE_STATUS.md); this log cannot mark a surface supported.

## 1. Evidence status at creation

No formal, scored runtime record in tests/records/ has yet established that one model or effort setting performs better than another for v1.2.1-rc.1.

A model/effort menu observed during an informal setup or a chat not run against a frozen runtime fixture is not a runtime pass, performance benchmark, or platform compatibility result.

The initial user-facing guidance is based on vendor documentation linked in USER_GUIDE.md, checked on 2026-12-11. Those sources describe vendor controls, not SkillScout performance.

## 2. What to record for every formal test

For every run, retain the existing required metadata and add optional model-context fields when the host exposes them:

| Field | What to record |
|---|---|
| model | Exact model label displayed by the host, including family/version where visible. |
| model_id (optional) | Stable provider model ID, only when explicitly visible or documented. Never guess it from a marketing label. |
| reasoning_effort (optional) | Exact effort/reasoning label, such as Low, Medium, High, Extra, xhigh, Max, or the literal host label shown. |
| thinking_mode (optional) | Whether extended/adaptive/thinking mode was enabled, disabled, always-on, or not exposed. |
| host_client (optional) | Web, Android/iOS app, desktop app, IDE, CLI, or cloud agent. |
| plan_tier (optional) | Generic entitlement tier only when material to availability; do not include account IDs or billing details. |
| prompt_id (optional) | Prompt/fixture identifier or User Guide prompt ID, where relevant. |
| setting_source (optional) | Vendor documentation URL or a note that the value was read from the UI. |

The existing required metadata fields in governance/score_runtime.py remain unchanged. Optional fields are documentation additions and do not alter the scorer's acceptance contract.

## 3. Recording and comparison rules

1. Keep the exact raw host response unedited in the appropriate tests/records/<surface>/<fixture>/run-<n>.md file.
2. Keep the existing run-<n>.meta.json fields required by the scorer. Add the optional fields above only when known.
3. Bind every record to the exact runtime package digest and fixture digest. A result from a different package cannot be reused for this release candidate.
4. Record the host surface, model, effort/thinking setting, client, and date exactly as observed. Use "unknown" or omit an optional field when the host does not expose it; do not infer hidden settings.
5. To compare two model or effort settings, use the same surface, package digest, fixture, prompt, tool availability, and materially equivalent session conditions. Change one setting at a time where practical.
6. A single run is an observation, not a general performance claim. Report repeated results, limitations, and confounding differences before updating the recommendation in USER_GUIDE.md.
7. Never edit or replace a failed raw run. Retain it and create a new run when the procedure requires a rerun.
8. Never put secrets, personal account identifiers, confidential user data, or private material in the record.

## 4. What this log does not establish

- A model/effort setting does not establish a host surface as SUPPORTED.
- A good-looking answer or model self-assessment is not a scorer pass.
- Higher effort does not compensate for missing evidence or a security blocker.
- Vendor documentation does not replace frozen fixture results.
- Results from one model, plan, locale, client, or host surface do not automatically transfer to another.

Update this log after each formal runtime test round. Update recommendations in USER_GUIDE.md only when supported by current vendor documentation or adequate comparable observations. Keep history; do not silently rewrite prior evidence.
