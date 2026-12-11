# Product DNA — SkillScout & Safety Gate

## Purpose

Reduce information asymmetry between AI-tool publishers and users by making pre-adoption evaluation more evidence-based, explicit about uncertainty, and traceable.

## Target users

Researchers, educators, developers, students, and organisations that need to assess AI skills, agents, MCP servers, plugins, extensions, or integrations before adoption. Initial use is personal/research oriented; the project does not claim production SaaS maturity.

## Core decision logic

`Discovery → Tier 0 → Tier 1 → Security Gate → Eligibility → Task Suitability → Recommendation → Quality Score → Ranking`

Security gate outcomes cannot be compensated by popularity, ratings, downloads, convenience, or quality scores. Unknown, missing, suspicious, stale, or insufficient evidence must not be interpreted as safe.

## Tracks

- **Track A:** inspectable distributed artefacts with no material remote backend dependency.
- **Track B:** hosted or closed-source implementation where relevant internals cannot be inspected.
- **Mixed:** inspectable client plus a material remote component that receives data or controls relevant behaviour.

Track B and Mixed have restricted assurance ceilings. Vendor marketing and user-supplied copies of audit reports cannot substitute for independent assurance.

## Human control and safety boundary

SkillScout does not install, execute, connect, authorise, pay for, publish, delete, or modify evaluated candidates or user data. The runtime skill is instruction-only and cannot technically enforce host permissions. A platform's own permission controls remain separate.

## Version policy

Published versions are immutable. A correction creates a new version and new digests. Historical source bundles, tests, shadow-run reports, and release notes are retained as evidence; they are not silently overwritten.


## User-facing discovery behaviour (v1.2.1-rc.1)
SkillScout automatically looks for a qualified alternative in the same user request when the requested/selected candidate fails. It checks the existing inventory first and may make one bounded supplemental pass using available retrieval tools. Every alternative goes through the identical non-compensatory security gate, eligibility, platform and task-fit checks. This is recommendation automation only: SkillScout never installs, connects or authorises a candidate. Each R3 candidate receives a separate R7 section; an actionable replacement cannot unlock steps for the rejected original.
