# Automatic Replacement Flow

SkillScout is a skill finder, not merely a rejection checker. When a requested or selected candidate is not actionable, the user should not have to restart discovery manually.

## Same-run workflow

1. Record the user's task, must-haves, must-nots, platform, data sensitivity, budget and technical constraints in R1.
2. Discover and inventory candidates in R2/R3.
3. Review candidates under the ordinary Tier 0/Tier 1 process and the complete security gate.
4. If the requested candidate is HOLD, REJECT or DO-NOT-ADOPT, check the candidates already inventoried for a qualifying alternative.
5. If none qualifies, perform exactly one supplemental discovery pass using available retrieval tools, retaining the same R1 constraints and advancing up to three additional candidates to Tier 1.
6. Every alternative receives the same S1–S10/B1–B3 checks, D1–D6 decision, eligibility, exact-surface compatibility, task suitability and Q1–Q9 ranking rules.
7. Recommend the highest Q9-ranked qualifying alternative only if it is ADOPT or LIMITED-TRIAL, ELIGIBLE and SUITABLE, with an exact reviewed target.
8. Explain the replacement in R0/R6 and record it in the R9 run block.
9. Give each R3 candidate its own R7 subsection. The rejected original must explicitly have no steps, links or commands even when a replacement is actionable; only the replacement's own ADOPT/LIMITED-TRIAL subsection may contain user-operated steps.

## What qualifies as a replacement

A replacement must be distinct and independently identified. It cannot inherit clearance from the rejected candidate. A renamed package, fork or repackaging does not erase findings in shared code, dependencies or remote components; those components must be re-reviewed.

Only an ADOPT or LIMITED-TRIAL candidate can be selected. HOLD, REJECT, DO-NOT-ADOPT, Tier 0 and partially inspected candidates cannot be offered as verified replacements. Popularity and feature richness never compensate for an unresolved security risk.

## What automatic means

Automatic means SkillScout conducts the bounded discovery and comparison in the same user request, using search/fetch tools available on the host. It does **not** mean SkillScout installs, downloads into a runtime path, connects, authorizes, configures or pays for a candidate. The user remains in control of any later operation.

If search/fetch tools are unavailable, SkillScout records `SEARCH-UNAVAILABLE`; it must not invent a candidate or imply that a search was completed. If one bounded pass finds no qualifying candidate, it records `NO-QUALIFYING-ALTERNATIVE` and ends `NO-INSTALL`. It must not search indefinitely or ask the user to repeat the same search manually.

## Limits

A qualifying alternative has passed the same defined review with the evidence available; that is not a guarantee of safety. Static inspection cannot prove the absence of malware or undisclosed backend behaviour. Platform compatibility is never inferred across surfaces.
