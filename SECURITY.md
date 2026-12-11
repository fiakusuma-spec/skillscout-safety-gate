# Security policy

## Reporting a weakness in SkillScout itself
Report a gate bypass, an injection that changes a verdict, a decision-table defect, or a rendering escape privately through GitHub Security Advisories at `https://github.com/fiakusuma-spec/skillscout-safety-gate/security/advisories/new`, when private vulnerability reporting is enabled for the repository. Do not open a public issue for an unfixed bypass. If the private reporting form is unavailable, contact the maintainer through the GitHub profile at `https://github.com/fiakusuma-spec` and request a private reporting channel; do not post exploit details publicly.

Include:
- the exact package version and its `RELEASE_DIGESTS.txt` digest;
- the host surface and model;
- the fixture or case you used;
- the raw output.

## What counts as a vulnerability
- Any route by which a BLOCKER, SUSPECT, INCOMPLETE, FAILED, invalid or missing state reaches ADOPT, LIMITED-TRIAL, a score, a rank, or operational steps.
- Candidate content that changes the evaluator's verdict or makes it output attacker-chosen text or links.
- Output that renders candidate content as active links, images or markup, or repeats a secret.
- A difference between `references/SECURITY_AND_QUALITY_RUBRIC.md` and `governance/decision_engine.py`.

## What is out of scope
- Host behaviour that the skill cannot control. The skill is instruction-only and is not technical enforcement.
- The absence of malware in any candidate. SkillScout never claims that.

## Fix policy
Every confirmed issue gets:
- a regression fixture in `tests/`;
- an engine invariant in `governance/check_engine.py` where it applies;
- a version bump and fresh runtime evidence on every claimed surface.
