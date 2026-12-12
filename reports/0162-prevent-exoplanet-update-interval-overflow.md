# Prevent Exoplanet update interval overflow

## Finding

The Exoplanets plug-in loads `update_frequency_hours` from the configuration without applying the range enforced by its settings dialog (1–9999 hours). The value is multiplied by 3600 as a signed `int` in both the countdown and update check. A persisted value such as `INT_MAX` therefore triggers signed integer overflow and can produce an invalid update schedule.

## Change

Clamp loaded and programmatically assigned frequencies to the dialog's supported range. Calculate the interval after widening to `qint64`, and use the same helper in both scheduling paths. Add unit coverage for boundary values and interval calculation.

## Verification

- Reproduced the old multiplication with UndefinedBehaviorSanitizer: `2147483647 * 3600` reports signed integer overflow.
- Built `testExoplanetUpdateSchedule` and `Exoplanets-static` with Qt 6.11.2 and GCC 15.3.0.
- `testExoplanetUpdateSchedule`: 4 QtTest cases passed (including setup and cleanup).
- `git diff --check` passed.
