# Reject invalid DeltaT algorithm values

## Finding

`setCurrentDeltaTAlgorithm()` is a Qt slot that accepted enum values outside the defined range. Its default switch branch left `deltaTfunc` null. Debug builds assert in `computeDeltaT()`; release builds can call the null function pointer.

## Change

Validate the enum before changing state. Ignore and log values outside the defined range. Add boundary tests for the accepted interval.

## Verification

- Built `stelMain` and `testDeltaT` with Qt 6.11.2 and GCC 15.3.0.
- `testDeltaT`: 26 QtTest cases passed, including the new enum range test.
- `git diff --check` passed for the patch.
