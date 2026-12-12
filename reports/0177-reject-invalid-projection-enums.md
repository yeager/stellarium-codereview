# Reject invalid projection enum values

## Finding

`setCurrentProjectionType()` is a Qt slot that accepted enum values outside the defined projection types. It stored the value and called `updateMaximumFov()`, which then requested a projector for that invalid type. Debug builds assert in the projector switch; release builds use the stereographic fallback while retaining the invalid enum as the current projection.

## Change

Validate the enum before changing state. Ignore invalid values and log them. Add coverage for every defined projection value and values immediately outside the valid range.

## Verification

- Built `stelMain` and `testStelProjector` with Qt 6.11.2 and GCC 15.3.0.
- `testStelProjector`: 14 QtTest cases passed, including the new enum range test.
- `git diff --check` passed for the patch.
