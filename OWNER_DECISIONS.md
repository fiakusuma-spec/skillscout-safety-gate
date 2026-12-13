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
