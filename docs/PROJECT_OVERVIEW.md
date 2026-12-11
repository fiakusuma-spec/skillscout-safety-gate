# Project Overview

SkillScout & Safety Gate is a security-first, vendor-neutral framework for discovering and evaluating AI tools, agent skills, MCP servers, plugins, and integrations.

## The problem

Users often select AI tools based on features, popularity, or recommendations. Those signals do not necessarily reveal artifact provenance, dependencies, permissions, credential handling, telemetry, data flows, hosted components, update behaviour, or platform compatibility.

## The approach

SkillScout captures the user's task and constraints, inventories candidates, inspects available evidence without executing candidate artefacts, and applies a non-compensatory security gate. Licence eligibility, exact-surface compatibility, and task suitability are evaluated separately.

When the requested candidate is not actionable, SkillScout checks alternatives already discovered and may perform one bounded supplemental discovery pass. Every alternative undergoes the same complete gates. SkillScout recommends; it does not install or authorize.

## Characteristics

- Evidence-labelled and fail-closed.
- Vendor-neutral.
- Non-compensatory security.
- Track-aware for inspectable artefacts, hosted services, and mixed client/backend systems.
- Plain-language R0 reporting with structured R1-R9 output.
- Bounded same-run replacement discovery.
- Explicit about evidence and enforcement limitations.

## Status

v1.2.1-rc.1 is a RELEASE CANDIDATE, not a stable release. Platform runtime evidence remains NOT-TESTED on the five target surfaces.

## Scope boundary

SkillScout is an instruction-only evaluation aid. It is not an antivirus, malware scanner, security certification, technical sandbox, or guarantee that a candidate is safe.
