# Correct chart extrema for negative data

## Finding

AstroCalc initialized chart maxima with `numeric_limits<double>::min()`, the smallest positive number. When every plotted value was negative, `findYRange()` returned a positive maximum and `findYMax()` failed to identify any data point as the maximum. This distorted charts of below-horizon altitude and negative magnitudes, and could misplace transit markers.

## Change

Calculate chart ranges and maxima from the actual finite points. Return a neutral zero range for empty series. Add regression coverage for all-negative and empty data.

## Verification

- Before the fix, the regression test got `2.225073858507201e-308` instead of `-2` as the maximum.
- Built `stelMain` and `testComputations` with Qt 6.11.2 and GCC 15.3.0.
- `testComputations`: 29 QtTest cases passed after the fix.
- `git diff --check` passed for the changed source and test.
