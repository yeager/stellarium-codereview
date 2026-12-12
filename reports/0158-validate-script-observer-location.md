# Validate scripted observer locations

## Finding

`core.setObserverLocation(longitude, latitude, altitude, ...)` passed script-supplied coordinates to `moveObserverTo()` without checking geographic ranges or finiteness. When altitude exceeded the `-1000` sentinel, it also passed the value directly to `qRound()`, which requires a representable integer result.

## Change

Reject invalid coordinates and unrepresentable altitude before modifying the observer. Preserve the existing `altitude <= -1000` behavior, which leaves the current altitude unchanged.

## Validation

Built `stelMain` and `testLocationDistance` with Qt 6.11.2. The coordinate and altitude validation helpers used by this call are covered by the existing boundary, NaN, infinity, and integer-range cases; all 13 test cases passed. `git diff --check` passed.
