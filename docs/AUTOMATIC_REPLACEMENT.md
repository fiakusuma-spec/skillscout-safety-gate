# Automatic Replacement Discovery

SkillScout is a skill finder, not merely a rejection checker. When the requested candidate is not actionable, the user should not have to restart the search manually.

```mermaid
flowchart TD
  R[Keep original R1 task and constraints] --> C[Review requested candidate]
  C --> A{Actionable?}
  A -->|Yes| O[Report original candidate]
  A -->|No| I[Check candidates already inventoried]
  I --> Q{Qualifying alternative?}
  Q -->|Yes| G[Apply full gates and compare]
  Q -->|No| S{Retrieval tools available?}
  S -->|No| U[SEARCH-UNAVAILABLE]
  S -->|Yes| B[One bounded supplemental pass]
  B --> N[Advance up to three candidates]
  N --> F[Full security, eligibility, platform and task checks]
  F --> P{Qualifying alternative?}
  P -->|Yes| Y[Recommend qualifying alternative]
  P -->|No| Z[NO-QUALIFYING-ALTERNATIVE]
  Y --> O2[Candidate-scoped R0/R7/R9]
  Z --> O2
  U --> O2
```

## Rules

1. Reuse the original R1 requirements.
2. Check the existing inventory first.
3. Perform at most one supplemental search pass.
4. Advance no more than three additional candidates to review.
5. Apply S1-S10/B1-B3 as applicable, D1-D6, eligibility, exact-surface compatibility, task suitability, and permitted Q1-Q9 ranking to each alternative.
6. Recommend only an actionable ADOPT or LIMITED-TRIAL candidate that is ELIGIBLE and SUITABLE.
7. Forks, renamed packages, and repackaging do not inherit clearance.
8. If retrieval is unavailable, return SEARCH-UNAVAILABLE; do not invent candidates.
9. If no candidate qualifies, return NO-QUALIFYING-ALTERNATIVE and NO-INSTALL.
10. Never install, execute, import, connect, authorize, configure, or pay for a replacement.

Every candidate gets a separate R7 subsection. A rejected original must not receive operational instructions even when a replacement is actionable.

The workflow is specified and has local synthetic coverage. Successful networked replacement selection and cross-platform behaviour remain NOT-TESTED until reproducible runtime records exist.
