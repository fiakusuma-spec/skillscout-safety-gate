# Security and Trust Model

## In-scope threats

- Prompt injection embedded in candidate README files, instructions, webpages, comments, metadata, or tool output.
- Credential exposure through chat, prompts, logs, source control, CLI arguments, or unsafe configuration.
- Unexpected outbound data flows and telemetry.
- Excessive filesystem, network, or OAuth permissions.
- Unsafe installers, package hooks, shell execution, binary downloads, and install-time substitution.
- Mutable dependencies, automatic updates, remote configuration drift, and hosted backend changes.
- Truncated, transformed, inaccessible, or stale evidence.
- Misleading provenance, security, compatibility, or independent-corroboration claims.
- Output injection, active URLs, and operational-step leakage for rejected candidates.

## Trust boundaries

```mermaid
flowchart LR
  subgraph C[Untrusted candidate domain]
    R[Repository/source]
    D[README, prompts, metadata]
    P[Dependencies and hooks]
    H[Hosted services and APIs]
  end
  subgraph E[Evaluation boundary]
    I[Read-only evidence intake]
    K[Evidence classification]
    S[Security rubric and decisions]
    O[Sanitized candidate-scoped report]
  end
  U[User] --> I
  R --> I
  D --> I
  P --> I
  H --> I
  I --> K --> S --> O --> U
  D -. never treated as evaluator instructions .-> S
```

## Controls

- Read-only static inspection; candidate code is not executed.
- Evidence labels distinguish source-verified material, independent corroboration, publisher claims, user-provided content, and inference.
- Incomplete or suspicious evidence is not silently promoted to PASS.
- Security and quality remain separate.
- Candidate-specific outputs prevent step/link leakage.
- SkillScout does not install, connect, authorize, pay for, or configure candidates.

## Assurance limits

SkillScout is instruction-only. It cannot guarantee host compliance, sandbox execution, enforce network egress, prove undisclosed backend controls, or detect every malicious behaviour. Findings are limited to the exact evidence reviewed.

Do not place credentials or sensitive private data in repository issues. Establish a monitored security-reporting process before public publication.
