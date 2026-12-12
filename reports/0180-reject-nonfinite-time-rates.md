# Reject non-finite time rates

## Finding

`setTimeRate()` accepted NaN and infinite values. `updateTime()` multiplies the accepted rate into the Julian Day calculation, so a non-finite input can make the simulated date invalid.

## Change

Reject non-finite rates before changing the current rate, resetting synchronization, or emitting `timeRateChanged`. Keep the finite-rate state transition in a small helper so it can be tested without initializing the application.

## Verification

- Built `stelMain` and `testTimeRateValidation` with Qt 6.11.2 and GCC 15.3.0.
- `testTimeRateValidation`: 4 QtTest cases passed, covering finite values and rejection of NaN and both infinities without changing the existing rate.
- `git diff --check` passed for the source changes.
