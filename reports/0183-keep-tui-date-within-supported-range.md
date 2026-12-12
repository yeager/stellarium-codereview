# Keep TUI dates within the supported range

## Finding

`TuiNodeDateTime` could step its local date outside the Julian Day range enforced by `StelCore::setJD()`. The core rejected the emitted date, while the TUI node retained and displayed the out-of-range value.

## Change

Check year, month, day, hour, minute, and second edits against the shared Julian Day range before updating the node value. Add a regression test for stepping beyond the upper boundary.

## Verification

- Before the fix, the regression test emitted a date outside the supported range.
- Built `testTuiNodeDateTime` with Qt 6.11.2 and GCC 15.3.0.
- `testTuiNodeDateTime`: 3 QtTest cases passed after the fix.
- `git diff --check` passed for the changed source and test.
