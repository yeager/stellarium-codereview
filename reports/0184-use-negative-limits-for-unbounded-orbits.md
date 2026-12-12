# Use negative limits for unbounded orbit dates

## Finding

Unbounded Kepler orbits reported `numeric_limits<double>::min()` as the lower date limit. That is the smallest positive value, so AstroCalc treated any negative Julian Day as outside the orbit's valid range and skipped closest-approach calculations.

## Change

Use `numeric_limits<double>::lowest()` for the lower bound of unbounded orbit ranges, including the fallback range returned by `Planet`. Add a regression test for an orbit with no validity-window limit.

## Verification

- Before the fix, the regression test failed because the reported lower bound was positive.
- Built `testSiderealTime` with Qt 6.11.2 and GCC 15.3.0.
- `testSiderealTime`: 6 QtTest cases passed after the fix.
- `git diff --check` passed for the changed source and test.
