# Copilot task — import approved SkillScout RC.1 source package

Work on branch `repository/professionalize-v1.2.1-rc.1` only.

Read:
- `AGENTS.md`
- `.github/copilot-instructions.md`
- `docs/SOURCE_IMPORT_RUNBOOK.md`

The maintainer will upload the exact archive `SkillScout_Repository_v1.2.1-rc.1_PRIVATE_READY_FOR_UPLOAD.zip` to the root of this branch.

## Task

Perform a **source import only**. Extract the approved archive into its exact repository-relative paths. Do not re-author, paraphrase, modernize, refactor, rename, or otherwise change the contents of canonical runtime, rubric, schema, engine, governance, test, fixture, oracle, or versioned manifest files.

Before extraction, inspect the archive listing for unsafe paths, symlinks, duplicate paths and case collisions. Extract regular files only.

Use the source archive as the canonical source for runtime, governance, test, fixture, oracle, LICENSE, provenance and release-status files. Keep the repository's supplemental diagrams and professional documentation where they do not conflict. Resolve same-path collisions conservatively and document each one.

After extraction:
1. Verify every archive regular file is present under the same relative path.
2. Validate `FILE_HASHES_SHA256.txt` against the imported source files.
3. Validate `RELEASE_DIGESTS.txt` only against the distribution files actually present in the archive; do not invent missing packages.
4. Confirm v1.2.1-rc.1 version consistency across SKILL frontmatter, rubric, output schema, governance metadata, manifests and changelog.
5. Confirm the branch still says RELEASE-CANDIDATE and all five platform surfaces remain NOT-TESTED.
6. Remove the temporary uploaded source ZIP from the branch after successful verification.
7. Commit the import on this branch only.

Do not:
- run candidate scripts, installers, binaries, package hooks or MCP servers;
- install dependencies;
- execute the imported runtime skill;
- change D1-D6, H1-H13, B1-B3, Q1-Q9 or protected semantics;
- weaken/delete a test to obtain PASS;
- change repository visibility;
- merge to main, create a tag, or publish a release.

## Deliverable

Report:
- archive path safety result;
- exact file count imported;
- same-path collisions and their resolution;
- SHA-256 manifest result;
- static checks run and results;
- tests not run;
- residual risks.

This is not a code-audit or code-fix task. Stop after the source import is verified. Do not start a general audit or implement other fixes.
