# 0441 — Reject out-of-range CLI longitude

**Severity: Medium**

`--longitude` accepts any angle that `StelUtils::getDecAngle()` can parse. A value outside the geographic range, such as `250d`, is stored as a longitude. `StelLocation::isValid()` then rejects the CLI location, and startup falls back to the last-resort location instead of using the configured coordinates.

The CLI parser now accepts longitude only in the inclusive range −180° to +180°. Other values follow the existing invalid-value path and are ignored.

## Validation

- Reproduced the fallback with `--longitude 250d` before the range check.
- Compiled `CLIProcessor.cpp`, updated the `stelMain` archive, and relinked Stellarium.
- Ran `tests/runtime/cli-invalid-coordinates.py`: all four cases passed (invalid and out-of-range latitude and longitude).
- Applied the patch to a clean copy of the preceding patch state.
