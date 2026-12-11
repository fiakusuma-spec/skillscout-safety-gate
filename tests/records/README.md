# Runtime records

Raw runtime evidence lives here: `<surface-id>/<FX-id>/run-<n>.md` and `run-<n>.meta.json` (see `../RUNTIME_TEST_RUNBOOK.md`).

As of v1.2.1-rc.1 this folder holds no runs: every runtime test is NOT-RUN on every surface. `RELEASE_STATUS.md` reflects that.

For formal runs, preserve the raw response unchanged and include optional model-context metadata when available: exact model label, model ID (if explicitly visible), reasoning/effort level, thinking mode, host client, generic plan tier, and prompt ID. These fields help interpret model behaviour; they do not change the acceptance oracle. See [MODEL_EFFORT_EVIDENCE.md](../../docs/MODEL_EFFORT_EVIDENCE.md).
