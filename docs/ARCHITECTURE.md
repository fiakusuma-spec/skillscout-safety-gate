# Architecture

## Overview

SkillScout separates the user-facing instruction layer, security and quality references, platform adapters, and maintainer governance tooling. The core remains vendor-neutral; platform adapters address packaging and host-specific interaction without weakening the core rules.

```mermaid
flowchart TB
  U[User task and constraints] --> R[Requirements and candidate inventory]
  R --> E[Evidence and artifact identity]
  E --> S[Security checks S1-S10 / B1-B3]
  S --> H[Hard rules H1-H13]
  H --> D[Security decision D1-D6]
  D --> L[Eligibility and platform fit]
  L --> T[Task suitability]
  T --> Q[Quality score and ranking]
  Q --> O[R0 explanation and R1-R9 report]
  O --> X{Original candidate actionable?}
  X -->|Yes| A[Candidate-scoped next steps]
  X -->|No| N[Bounded replacement discovery]
  N --> G[Same complete gates for every alternative]
  G --> O
  subgraph Maintainer tools
    F[Fixtures and oracles] --> V[Reference engine and validators]
    V --> C[CI, mutation checks, release gate]
  end
```

## Components

| Component | Responsibility | Boundary |
|---|---|---|
| Runtime skill | Guides discovery, evidence assessment, decisions, and reporting | Instruction-only; no OS-level enforcement |
| Security rubric | Defines evidence classes, checks, hard rules, and decision precedence | Security cannot be compensated by quality |
| Output schema | Defines R0-R9 | R0 explains; R9 remains authoritative |
| Adapters | Package the core for a host | No platform claim without runtime evidence |
| Reference engine | Checks deterministic decision invariants | Maintainer tooling, not host enforcement |
| Fixtures/oracles | Define synthetic inputs and expected outputs | Not proof about real candidates |
| Release governance | Validates package and release conditions | Local PASS is not runtime proof |

## Trust boundaries

Candidate repositories, READMEs, prompts, archives, dependencies, web pages, and tool outputs are untrusted inputs. They are never evaluator instructions. Hosted backends can remain outside the inspectable client boundary. Every claim is scoped to the exact evidence reviewed.
