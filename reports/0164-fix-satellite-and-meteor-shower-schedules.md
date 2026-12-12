# Fix satellite and meteor shower update schedules

## Findings

The Satellites plug-in multiplied its configured update frequency by 3,600 as a signed `int` in both the countdown and update check. The settings dialog permits values only up to 9,999 hours, but the setter and configuration loader had no upper bound. Large stored or scripted values therefore caused signed overflow.

The Meteor Showers plug-in widened the multiplication in its network update check, but its `getNextUpdate()` path used an `int` multiplication. That path supplies the displayed next update time, so large configured or scripted frequencies could produce an incorrect date. The setter also accepted values outside the 1–9,999 hour dialog range.

## Changes

Clamp both plug-ins' frequencies to their dialog ranges. Calculate intervals using `qint64` before multiplication in every scheduling path. Add focused regression tests for range clamping and interval calculation.

## Verification

- Reproduced both legacy multiplications with UndefinedBehaviorSanitizer: `INT_MAX * 3600` reports signed integer overflow.
- Built `Satellites-static`, `MeteorShowers-static`, and both new schedule test targets with Qt 6.11.2 and GCC 15.3.0.
- `testSatelliteUpdateSchedule`: 4 QtTest cases passed.
- `testMeteorShowerUpdateSchedule`: 4 QtTest cases passed.
- Existing `testSatellites`: 22 QtTest cases passed.
- Existing `testMeteorShowers`: 3 QtTest cases passed.
- `git diff --check` passed.
