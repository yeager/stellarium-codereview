# Reject invalid mount modes

## Finding

`setMountMode()` is a Qt slot exposed to scripts. It accepted enum values outside the four defined mount modes, stored them, and immediately called `setViewDirectionJ2000()`. The coordinate conversion switches have no fallback for invalid values: debug builds assert, while release builds can replace the view direction with a zero vector.

## Change

Validate the mode before changing state. Ignore invalid values and log them. Test the slot with values below and above the enum range and verify that the current mode is preserved.

## Verification

- Built `stelMain` and `testMovementDuration` with Qt 6.11.2 and GCC 15.3.0.
- `testMovementDuration`: 5 QtTest cases passed, including invalid values `-1` and `4`.
- CTest: 82 tests passed; 8 tests were not run because their executables were not built in this configuration (Calendars, NavStars, HistoricalSupernovae, TUI and INDI targets).
- `git diff --check` passed for the patch.
