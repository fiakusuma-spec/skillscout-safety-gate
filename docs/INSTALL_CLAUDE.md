# Install SkillScout on Claude

**Package:** SkillScout & Safety Gate v1.2.1-rc.1  
**Install one file:** `skillscout-safety-gate-v1.2.1-rc.1-skill.zip`

## Before you start

Download the complete skill ZIP directly: [SkillScout v1.2.1-rc.1 (ZIP)](https://github.com/fiakusuma-spec/skillscout-safety-gate/raw/refs/heads/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.zip?download=1). You can optionally verify the downloaded file against the [SHA-256 checksum](https://raw.githubusercontent.com/fiakusuma-spec/skillscout-safety-gate/main/downloads/skillscout-safety-gate-v1.2.1-rc.1-skill.sha256).

This link downloads the actual SkillScout package, not the repository source ZIP and not a GitHub Actions artifact. Do not upload the three Markdown files separately.

## Install

1. Open Claude in a web browser and go to **Settings**.
2. Open **Plugins**, then select the **Skills** filter.
3. Choose **Find and add more plugins**.
4. Choose **Upload a plugin**.
5. Select the single file `skillscout-safety-gate-v1.2.1-rc.1-skill.zip`, then confirm the upload.

Menu labels can change. Use Claude's current upload page if its layout differs.

## What a successful upload should look like

Claude should validate and add **one** skill named `skillscout-safety-gate`.

The uploaded ZIP has this internal structure:

```text
skillscout-safety-gate/
├── SKILL.md
└── references/
    ├── SECURITY_AND_QUALITY_RUBRIC.md
    └── OUTPUT_SCHEMA.md
```

The two files under `references/` belong to the same skill. They are not separate skills and must not be uploaded individually.

After upload:

1. Return to **Settings → Plugins → Skills**.
2. Find `skillscout-safety-gate` in the skills list.
3. Confirm that it is enabled/active. If Claude shows an enable control, turn it on.
4. Start a new conversation and ask Claude to confirm that it detects the installed skill and can read both required references.

## If validation fails

- If Claude reports that `SKILL.md` must start with YAML frontmatter, you probably uploaded a reference Markdown file by itself or selected the wrong archive. The packaged `SKILL.md` already begins with the required frontmatter.
- If Claude reports a missing reference, do not upload the reference as a separate skill. Check that you selected the complete skill ZIP and that the two files are inside its `references/` directory.
- If Claude adds more than one skill, stop and remove/disable the unintended entries before retrying with the single ZIP.
- If the skill does not appear in the active list, it is not confirmed as installed and enabled. Do not describe a document-only chat attachment as a persistent installation.

## Important distinction

Attaching the three Markdown files to an ordinary conversation is a temporary document-based test. It does not install a persistent skill.

Uploading the single ZIP through Claude's Skills upload page is the installation route. Installation alone does not prove runtime compatibility. The Claude surface remains `NOT-TESTED` until the formal fixture runs are completed and recorded under `tests/RUNTIME_TEST_RUNBOOK.md`.

## Package integrity

The build produces a `.zip` and a byte-identical `.skill` package. The expected SHA-256 digests are recorded in `RELEASE_DIGESTS.txt` and `dist/DIST_SHA256SUMS.txt`. When a signed GitHub Release is available, prefer its published asset and verify its digest against the accompanying checksum file.
