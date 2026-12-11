# Maintainer Workflow

```mermaid
flowchart TD
  I[Problem report] --> A[Audit-only review]
  A --> E{Reproducible defect?}
  E -->|No| N[Record preference or unverified hypothesis]
  E -->|Yes| P[Minimal fix plan and regression risk]
  P --> B[Dedicated branch]
  B --> C[Focused change]
  C --> T[Fixtures, oracles and governance checks]
  T --> R[Review diff and protected invariants]
  R -->|Fail| C
  R -->|Pass| M[Maintainer approval]
  M --> PR[Pull request review]
  PR --> G[Release gate and owner-authorized tag]
```

## Before changing

- Identify exact version and artifact.
- Read AGENTS.md and relevant specifications.
- Identify affected invariants and tests.
- Classify findings as confirmed, partially confirmed, unverified, or preference.

## Before merging

- Inspect the entire diff.
- Verify tests ran against current files.
- Inspect fixture/oracle pairs.
- Check for secrets, untrusted execution, mutable dependencies, and version drift.
- Keep missing runtime evidence explicitly NOT-TESTED.

## Before releasing

- Satisfy the release gate.
- Verify source and distribution digests.
- Pin third-party workflow actions to full commit SHAs.
- Verify build attestation from the approved workflow.
- Obtain explicit maintainer approval for visibility, tag, and publication.
