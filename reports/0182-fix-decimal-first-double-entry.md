# Fix decimal-first double entry

## Finding

In the text user interface, entering a decimal point before the first digit in a `TuiNodeDouble` cleared the edit buffer. The next digit was parsed as an integer, so typing `.5` set the value to `5`.

## Change

Initialize the buffer with `0.` when the first digit follows a leading decimal point. Add a regression test for entering `.5`.

## Verification

- Before the fix, the regression test failed: the emitted value was `5` instead of `0.5`.
- Built `testTuiNodeNumeric` with Qt 6.11.2 and GCC 15.3.0.
- `testTuiNodeNumeric`: 7 QtTest cases passed after the fix.
- `git diff --check` passed for the changed source and test.
