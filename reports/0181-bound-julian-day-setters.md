# Bound Julian Day setters

## Finding

`setJD()` and `setJDE()` accepted dates outside the range enforced by `updateTime()`. Extreme or non-finite values could reach calendar and DeltaT calculations before the runtime limit was applied.

## Change

Share the existing Julian Day limits between `updateTime()` and direct setters. Reject out-of-range UT and TT values before changing the current date or computing DeltaT.

## Verification

- Built `stelMain` and `testJulianDayValidation` with Qt 6.11.2 and GCC 15.3.0.
- `testJulianDayValidation`: 4 QtTest cases passed, covering both supported boundaries, an in-range date, out-of-range values, NaN, and infinities.
- `git diff --check` passed for the source changes.
