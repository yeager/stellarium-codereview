# Finish updates with invalid satellite sources

**Severity: Medium**

`updateFromOnlineSources()` entered `Updating` and created a progress bar before checking source URLs. Invalid URLs were skipped without creating network replies. If all configured URLs were invalid, no completion callback ran, leaving the update state stuck and blocking later updates. With a mix of valid and invalid sources, the progress maximum also counted skipped URLs.

Filter source URLs before starting. If none are valid, mark the attempt and report `OtherError` without creating a progress bar. For mixed lists, track only valid sources and use their count for progress.

## Validation

- `testSatelliteUpdateSchedule`: passed, including all-invalid and mixed source lists and auto-add flag preservation.
- `Satellites-static` built successfully.
- No network request is made by the regression tests.
- `git diff --check`: passed.
