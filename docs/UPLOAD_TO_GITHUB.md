# Upload the prepared repository to GitHub (keep it private)

This guide applies to the current private repository:
`https://github.com/fiakusuma-spec/skillscout-safety-gate`

## Before uploading
- Confirm the repository visibility is still **Private**.
- Download and retain the current repository snapshot as a backup.
- The prepared source is `v1.2.1-rc.1` and remains **RELEASE-CANDIDATE**.
- Do not create a tag, GitHub Release, package, public fork, or visibility change.
- Do not upload generated `dist/` outputs. The repository workflow builds those when explicitly triggered by the maintainer's release process.

## Upload using GitHub's web interface
1. Download and extract `SkillScout_Repository_v1.2.1-rc.1_PRIVATE_READY_FOR_UPLOAD.zip` on your device.
2. Open the private repository and choose **Add file → Upload files**.
3. Select the extracted repository contents, not the outer ZIP. Preserve all folder paths, including `.github/` and `skillscout-safety-gate/`.
4. If the mobile file picker cannot select folders or hidden files, stop. Do not upload a partial tree. Use a desktop browser or a Git-capable environment instead.
5. Review the changed-file list. It should include the full repository tree, not only README and docs.
6. Commit the upload to a new branch named `repository/bootstrap-v1.2.1-rc.1`, not directly to `main`, if GitHub offers branch selection in the upload flow. If the web UI only offers the default branch, stop and use a branch-capable workflow rather than overwriting `main`.
7. Keep the repository private and do not create a release or tag.

## After upload
- Check that `AGENTS.md`, `.github/copilot-instructions.md`, `governance/`, `skillscout-safety-gate/`, and `tests/` are present.
- Confirm `RELEASE_STATUS.md` still says RELEASE-CANDIDATE and all five platforms are NOT-TESTED.
- Ask Copilot to perform the audit-only task on the bootstrap branch. Do not ask it to edit until the audit report has been reviewed.

## Important
GitHub's web uploader does not treat a ZIP archive as a repository tree. Uploading the ZIP itself would leave the repository with one archive file and would not prepare the project for Copilot code review. Preserve the extracted directory structure.
