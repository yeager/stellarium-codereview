# 0446 — Ignore cancelled satellite file selection

**Severity: Low**

When automatic TLE updates are disabled, cancelling the file chooser returns an empty list. `SatellitesDialog::updateTLEs()` passed that list to `updateFromFiles()`. The update code marked the current time as `last_update` before detecting that no TLE data was loaded, then reported an update error. Re-enabling automatic updates could defer the next check for the configured interval.

The dialog now returns when the file chooser returns no paths, before starting an update.

## Validation

- Compiled `SatellitesDialog.cpp` with the configured CMake build rules.
- Confirmed the empty-selection path returns before `updateFromFiles()`, so it cannot change `last_update` or report an update failure.
- Applied the patch to a clean copy of the preceding patch state.
