# Owner decisions (v1.2.1-rc.1)

The open owner items from v1.1.2 (licence, maintainer, canonical source, provenance method) were decided on **2026-12-10** by the maintainer's delegate (Claude, acting on the owner's explicit instruction to decide on her behalf). Every decision can be changed by the owner before publication. After publication, the licence applies to the released version permanently.

| Item | Decision | Reason |
|---|---|---|
| Licence | **Apache-2.0** for all files (canonical text in `LICENSE`, SHA-256 `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`) | A security gate gains trust when it is auditable. Apache-2.0 allows broad adoption across Claude, Gemini, ChatGPT and Copilot, and adds an express patent licence. Section 6 reserves the name and brand "SkillScout" (see `NOTICE`), so the owner keeps the brand for paid services or a premium edition. |
| Maintainer | **Fia Dhatul Prima Kusuma** (ORCID `0009-0004-9627-7027`) | The owner of the package. Contact goes through the canonical repository's issue tracker, so no personal or institutional email is published in the package. |
| Copyright | `Copyright 2026 Fia Dhatul Prima Kusuma` | Stated in `NOTICE`. |
| Canonical source | **`https://github.com/fiakusuma-spec/skillscout-safety-gate`** | The owner's existing GitHub account. Status as of 2026-12-11: **PENDING-OWNER-APPROVAL**; the repository then existed as a PRIVATE repository. Changing visibility to PUBLIC and publishing the first tag/release remain separate owner decisions; the current recorded state is in `RELEASE_STATUS.md`. |
| Provenance | **GitHub artifact attestations** created by `.github/workflows/release.yml` when the owner pushes a `v*` tag | Keyless signing tied to the repository's workflow identity, so the owner never has to manage private keys. Anyone can verify the attestation with `gh attestation verify <file> --repo fiakusuma-spec/skillscout-safety-gate`. |
| Reference runtime surface | `claude-ai` | The release gate requires full runtime evidence on this surface before the package can be called RELEASED. |
| Claimed surfaces | `claude-ai`, `gemini-app`, `chatgpt-skills`, `chatgpt-gpt`, `github-copilot` | The owner's stated targets. Each surface stays NOT-TESTED until its runtime records pass (see `RELEASE_STATUS.md`). |
| Version | `1.2.1-rc.1` | The H8 rule, R0 output schema and same-run replacement workflow changed; D1–D6 decision logic and Q1–Q9 remain unchanged. It stays a release candidate until the release gate is met. |


## RC.3 decision notes
- The existing canonical repository was verified as `fiakusuma-spec/skillscout-safety-gate`, visibility PRIVATE, default branch `main`, on 2026-12-11.
- No repository visibility change, tag, release or public publication is performed by this build.
- The provenance action is pinned to `actions/attest-build-provenance@e8998f949152b193b063cb0ec769d69d929409be` (v2.4.0). The tag ref was resolved through the official GitHub repository; commit is the pinned target.

## Owner ratification record (2026-12-13)

The original entries above are unchanged. This is a separate, dated, append-only entry.

**Date of the owner's decision: 2026-12-13.** On this date the owner reviewed the decisions of 2026-12-10 that were made by the maintainer's delegate, and gave the choices below in writing in a working session. An AI agent recorded them here at that instruction. The choices are the owner's. The 2026-12-10 decisions were still made by the delegate on that date; this entry does not change that history.

| Item | Owner choice | Note |
|---|---|---|
| Licence | **RATIFIED**: Apache-2.0 | |
| Maintainer | **AMENDED**: identity and ORCID `0009-0004-9627-7027` ratified; the role wording in `AUTHORS.md` is amended to "Project Founder and Intellectual Contributor" | The wording is amended in a separate commit. It does not state or imply sole authorship of all code or implementation. |
| Copyright | **RATIFIED**: `Copyright 2026 Fia Dhatul Prima Kusuma` | |
| Canonical source | **RATIFIED**: `https://github.com/fiakusuma-spec/skillscout-safety-gate` | Repository identity and rename were verified by numeric repository ID 1495130644 on 2026-12-13. The repository is PRIVATE. This entry does not publish it. |
| Provenance | **RATIFIED** as the planned method only: GitHub artifact attestations | Status remains NOT-TESTED until an attestation is actually created and verified. None has been created. |
| Reference runtime surface | **RATIFIED**: `claude-ai` | |
| Claimed surfaces | **RATIFIED**: `claude-ai`, `gemini-app`, `chatgpt-skills`, `chatgpt-gpt`, `github-copilot` | Every surface keeps its NOT-TESTED status. |
| Version | **RATIFIED**: `1.2.1-rc.1` as a release candidate | It is not a stable release. |

### Owner decisions of 2026-12-12, recorded on 2026-12-13

| Decision | Owner choice |
|---|---|
| Initial validation hosts | **RECORDED**: `claude-ai` and `gemini-app`. This is the order of validation. It does not narrow the declared surfaces and is not a compatibility claim. |
| Token-saving rubric | **RECORDED**: remains conditional on a parity test. |
| Internal decision-model simplification | **RECORDED**: not urgent. |

### Limits of this entry

This entry changes no release status, publication state or test status. The package remains RELEASE-CANDIDATE. All five surfaces remain NOT-TESTED. No tag, release or attestation exists. Repository visibility is unchanged.

## Owner decisions recorded on 2026-12-14 (UTC)

This is a separate, dated, append-only entry. The entries above are unchanged.

**Date of the owner's decisions: 14 December 2026 (UTC), which is 15 December 2026 in WIB (UTC+7).** On this date the owner confirmed the decisions below in writing, in a working session. An AI agent recorded them here at the owner's instruction. The decisions are the owner's.

| Decision | Owner choice |
|---|---|
| Branch protection for `main` | **RECORDED**: adopted as the long-term policy for the `main` branch. This entry changes no GitHub setting; branch protection is not yet enabled. |
| Predecessor pull request #3 | **RECORDED**: it may be prepared only in a separate branch and must not be merged. It is not part of this repository. |
| Node.js 20 deprecation warning in CI | **RECORDED**: backlog only; not worked on now. No upgrade, dependency change or workflow change is made. |

### Limits of this entry

This entry changes no release status, publication state, test status, repository visibility, licence or GitHub setting. It records no decision about repository visibility. The package remains RELEASE-CANDIDATE. All five surfaces remain NOT-TESTED. No tag, release or attestation exists.
