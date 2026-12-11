# Repository upload status

## Completed on branch `repository/professionalize-v1.2.1-rc.1`

The branch contains the professional repository landing page, diagrams, project documentation, maintainer workflow, attribution metadata, release records, adapter guidance, and AI-agent guardrails.

The repository remains PRIVATE. The `main` branch has not been changed. The active branch is three commits ahead of `main`.

## Remaining source synchronization

The full canonical v1.2.1-rc.1 source package is **not yet imported**. The missing package groups include:
- runtime skill and canonical rubric/output schema;
- reference decision engine and governance scripts;
- 42 fixtures and 42 expected-output oracles;
- acceptance tests, runtime runbook, replacement test plan and records;
- complete Custom GPT adapter instructions;
- canonical LICENSE and versioned file/digest manifests.

The maintainer-approved import archive is:
`SkillScout_Repository_v1.2.1-rc.1_PRIVATE_READY_FOR_UPLOAD.zip`.

The GitHub connector used to prepare this branch can create and update UTF-8 text files, but it cannot directly transfer this local ZIP as a binary archive into the private repository. The maintainer therefore needs to upload this single ZIP file to the root of the active branch. This is the only manual upload step.

After the ZIP is uploaded, run the source-import-only Copilot task in `COPILOT_SOURCE_IMPORT_PROMPT.md`. Copilot must extract and verify the archive, not rewrite its contents. The detailed procedure is in `SOURCE_IMPORT_RUNBOOK.md`.

Until import and hash verification are complete:
- do not claim the complete source package is present;
- do not ask Copilot to audit or implement missing runtime source;
- keep the branch private and unmerged;
- preserve RELEASE-CANDIDATE and all five NOT-TESTED platform statuses.
