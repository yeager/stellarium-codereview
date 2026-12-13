# Replace initial TUI double on digit entry

**Severity: Medium**

## Defect

The first digit typed into a `TuiNodeDouble` was appended to the displayed initial value. Typing `3` over `1.5` therefore produced `1.53` instead of `3`.

## Fix

Clear the stored text when digit entry starts. Decimal-point entry still initializes its own `0.` buffer.

## Validation

Added `doubleDigitReplacesInitialValue`. Before the fix, the test observed 1.53 instead of 3.0. After the fix, the focused test and all 8 tests in `testTuiNodeNumeric` passed in the debug build.
