# Installing SkillScout on each surface (v1.2.1-rc.1)

## Start here: one package, one skill

For Claude, download and upload **[one file only (ZIP)](https://github.com/fiakusuma-spec/skillscout-safety-gate/raw/refs/heads/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.zip?download=1)**:

`skillscout-safety-gate-v1.2.1-rc.1-skill.zip`

That ZIP contains the complete runtime skill:

```text
skillscout-safety-gate/
├── SKILL.md
└── references/
    ├── SECURITY_AND_QUALITY_RUBRIC.md
    └── OUTPUT_SCHEMA.md
```

Do not upload the three Markdown files separately. Claude treats separately uploaded skill files as separate skill/plugin candidates, which can make the reference files fail validation because they do not have skill frontmatter. The references are data files loaded by `SKILL.md`, not independent skills.

For a one-off conversation, attaching all three Markdown files can be used as a temporary document-based workflow, but it is not a persistent skill installation. For persistent installation, use the single archive.

**Direct public download:** use the [single ready-to-upload ZIP](https://github.com/fiakusuma-spec/skillscout-safety-gate/raw/refs/heads/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.zip?download=1) or verify it with the [SHA-256 checksum](https://raw.githubusercontent.com/fiakusuma-spec/skillscout-safety-gate/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.sha256). Download the ZIP itself; do not download the repository source archive or a GitHub Actions artifact. v1.2.1-rc.1 remains a release candidate, not a stable release.

## Platform scope

The initial product scope covers **four ecosystems**: ChatGPT, Claude, Google Gemini, and GitHub Copilot. The release tracks **five host surfaces** because ChatGPT has two different deployment routes: ChatGPT Skills and the ChatGPT custom GPT adapter. These are two routes within one ecosystem, not two separate target ecosystems.

ChatGPT is the primary integration target. All five surfaces currently remain `NOT-TESTED`; the status of each exact route is recorded in the generated root `RELEASE_STATUS.md`. Do not describe any route as compatible or supported until its own runtime evidence passes and the generated status says `SUPPORTED`.

This document covers package and host installation steps only. For model selection, reasoning/effort settings, prompt starters, and user-facing workflow, use [docs/USER_GUIDE.md](../docs/USER_GUIDE.md). Formal model/effort observations are recorded in [docs/MODEL_EFFORT_EVIDENCE.md](../docs/MODEL_EFFORT_EVIDENCE.md).

Use only the archives in `dist/` and check their SHA-256 against `RELEASE_DIGESTS.txt`, or against the signed release once it is published. SkillScout is instruction-only. Do not grant it extra tool permissions.

Platform steps follow vendor documentation read on 2026-12-10; the pages are listed with what each supports in `governance/surfaces.json`. That documentation is the vendors' own statement, not a test: a surface counts as supported only when its runtime records pass (`RELEASE_STATUS.md`). Vendors change their menus; if a step differs, follow the vendor's current help page.

| Surface ID | Install | Vendor documentation |
|---|---|---|
| `claude-ai` | Upload the single `skillscout-safety-gate-v1.2.1-rc.1-skill.zip` in Claude's Settings → Plugins → Skills → Find and add more plugins → Upload a plugin. Do not upload `SKILL.md` plus the reference files as three separate skill uploads. | support.claude.com, "How to create custom skills" |
| `gemini-app` | On gemini.google.com (web) or the Gemini Mac app, open the Skills page from the sidebar (under Settings or Customize, depending on your version) and choose Upload. Upload the skill ZIP or folder if your version offers that; otherwise upload `SKILL.md` and add the two files in `references/` as the skill's files (SKILL.md finds them by name). The mobile apps cannot upload skill files. All files are plain text (`.md`), far under the 100 MB per-skill limit. | support.google.com/gemini, "About the transition from Gems to skills" |
| `chatgpt-skills` | ChatGPT Business, Enterprise, Healthcare or Edu: Plugins → Skills tab → Add → Upload from your computer → the skill ZIP. ChatGPT scans uploads before they become available. | help.openai.com, "Skills in ChatGPT" |
| `chatgpt-gpt` | Plans without Skills: create a custom GPT. The 8,000-character instruction limit is enforced by the GPT editor (a community report; no dated help article states it). Paste `INSTRUCTIONS.txt` from `…-chatgpt-gpt.zip` into Instructions (about 7,900 of the 8,000 characters allowed; GOV-12 enforces the limit). Upload the three files in `knowledge/` as Knowledge. Enable web search; disable code execution and image generation. | help.openai.com, custom GPTs |
| `github-copilot` | Copy the folder `skillscout-safety-gate/` to `.github/skills/` in a repository (project skill) or to `~/.copilot/skills/` (personal skill). GitHub's documentation lists agent mode in VS Code, Visual Studio and JetBrains IDEs (support depends on the IDE version), Copilot CLI and the cloud agent. Do not add `allowed-tools`. | docs.github.com, "Agent skills" |

## Other hosts that read the same folder format (not tested, not supported)

According to their own documentation, these hosts load Agent Skills folders. Nothing here has been run on them:
- Claude Code: `~/.claude/skills/`
- Gemini CLI: `~/.gemini/skills/` or `.gemini/skills/`; the feature may be experimental in your version
- OpenAI Codex: `~/.agents/skills/`

Do not describe them as supported until their runtime records pass.

## After installing

Ask the skill something like "Find a skill that formats Markdown tables and vet it". Confirm that the reply follows the R0–R9 structure and ends with the R9 blocks. Then run the fixtures in `tests/RUNTIME_TEST_RUNBOOK.md`.
