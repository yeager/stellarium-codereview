# Prevent catalog update frequency overflow

## Finding

Pulsars, Quasars and Supernovae load `update_frequency_days` from configuration without enforcing the 1–9999 day range used by their settings dialogs. Their countdown and update checks multiply the signed `int` by 86,400 before calling `QDateTime::addSecs()`. A stored value such as `INT_MAX` causes signed overflow and can schedule an invalid update time.

## Change

Clamp loaded and programmatically assigned frequencies to the dialog range. Calculate the interval after widening the value to `qint64`. Use the shared helper for each countdown and update check, with regression tests for range handling and interval calculation.

## Verification

- Reproduced the previous multiplication under UndefinedBehaviorSanitizer: `2147483647 * 86400` reports signed integer overflow.
- Built `Pulsars-static`, `Quasars-static`, `Supernovae-static` and `testCatalogUpdateFrequency` with Qt 6.11.2 and GCC 15.3.0.
- `testCatalogUpdateFrequency`: 4 QtTest cases passed (including setup and cleanup).
- `git diff --check` passed.
