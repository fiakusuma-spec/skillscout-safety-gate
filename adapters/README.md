# Platform adapters and packaging

SkillScout's core is vendor-neutral. An adapter describes packaging and host-specific interaction; it does not alter the security rubric or prove platform compatibility.

| Surface ID | Platform | Intended packaging | Runtime status |
|---|---|---|---|
| claude-ai | Claude apps | Skill folder or .skill / ZIP package | NOT-TESTED |
| gemini-app | Gemini App | Skill upload where available | NOT-TESTED |
| chatgpt-skills | ChatGPT Skills | Skill ZIP | NOT-TESTED |
| chatgpt-gpt | ChatGPT Custom GPT | Instructions plus knowledge files | NOT-TESTED |
| github-copilot | GitHub Copilot agent skills | Skill folder in a supported skills path | NOT-TESTED |

See RELEASE_STATUS.md before making any compatibility statement. Adapter presence is not test evidence.

## Installation boundary

SkillScout evaluates candidates; it does not install, connect, authorize, or configure them. Installing SkillScout itself on a host is separate from operating a candidate.
