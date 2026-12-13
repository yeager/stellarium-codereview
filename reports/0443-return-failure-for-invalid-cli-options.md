# 0443 — Return failure for invalid CLI options

**Severity: Low**

When a command-line option has an invalid value, `parseCLIArgsPostConfig()` logs a critical error and exits with status 0. Shell scripts and launchers can therefore treat a failed invocation as successful.

The option-error handler now exits with status 1, matching the earlier command-line parsing error handler.

## Validation

- Reproduced with `--full-screen maybe`: Stellarium logged `optarg_type` and exited with status 0 before the fix.
- Compiled `CLIProcessor.cpp`, updated the `stelMain` archive, and relinked Stellarium.
- Ran `tests/runtime/cli-invalid-option-exit.py`: PASS; the invalid value returns a nonzero status.
- Applied the patch to a clean copy of the preceding patch state.
