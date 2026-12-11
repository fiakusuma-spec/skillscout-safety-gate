# Decision Model

Security, eligibility, task suitability, recommendation, scoring, and ranking are separate dimensions.

```mermaid
flowchart TD
  A[Applicable checks and hard rules] --> B{D1-D6}
  B -->|BLOCKER| R[REJECTED / BLOCKED]
  B -->|SUSPECT, INCOMPLETE, FAILED, unknown target| U[UNVERIFIED / BLOCKED]
  B -->|Unresolved conditions| C[CONDITIONAL / HOLD]
  B -->|All required checks complete| P[APPROVED / CLEARED-FULL]
  R --> E[Eligibility E1-E2]
  U --> E
  C --> E
  P --> E
  E --> T[Task suitability T1]
  T --> Q{Recommendation permits scoring?}
  Q -->|Yes| S[Quality scoring and ranking]
  Q -->|No| N[No operational steps for candidate]
```

The diagram is explanatory; the current rubric and technical specification remain authoritative for predicates, precedence, exceptions, and output tuple.

## Non-compensatory security

Stars, downloads, reviews, feature quality, convenience, and Q1-Q9 scores cannot neutralize a BLOCKER, SUSPECT, mandatory INCOMPLETE, FAILED security condition, invalid tuple, or unresolved mandatory evidence.

## R0 and R9

R0 translates the result into plain language. It cannot change R9, claim absolute safety, call N/A a verified strength, or make claims broader than the evidence reviewed.

## Candidate-scoped R7

Every candidate receives its own R7 section. A replacement may have its own user-operated steps only if that replacement is independently actionable. It cannot unlock steps for the rejected original.
