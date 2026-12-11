# Contributing

SkillScout is maintainer-led during the release-candidate phase.

Before proposing a change, read AGENTS.md, README.md, docs/PRODUCT_DNA.md, and the relevant specification. Describe the problem with reproducible evidence and identify affected files, invariants, fixtures, and expected outputs.

Every behaviour change must:
- preserve protected invariants or reference an approved amendment;
- include or update fixtures and full expected-output oracles;
- record exact test commands and results;
- label unrun tests NOT-TESTED;
- avoid new dependencies unless necessary and justified;
- exclude secrets, private user data, and unlicensed candidate artefacts.

Do not change release status, create tags, publish packages, or merge changes without maintainer approval.
