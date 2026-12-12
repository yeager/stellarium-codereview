# Prevent Novae update interval overflow

## Finding

The Novae plug-in reads `update_frequency_days` from configuration without applying the 1–9999 day range used by its settings dialog. It multiplies that signed `int` by 86,400 before calling `QDateTime::addSecs()`. Values such as `INT_MAX` overflow during scheduling and can produce an invalid update time.

## Change

Clamp loaded and programmatically assigned frequencies to the dialog range. Widen the value before calculating seconds, and use the shared calculation for the countdown and update check. Add tests for both range boundaries and interval overflow.

## Verification

- Reproduced the old multiplication with UndefinedBehaviorSanitizer: `2147483647 * 86400` reports signed integer overflow.
- Built `testNovaUpdateSchedule` and `Novae-static` with Qt 6.11.2 and GCC 15.3.0.
- `testNovaUpdateSchedule`: 4 QtTest cases passed (including setup and cleanup).
- `git diff --check` passed.
