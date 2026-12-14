# Reject unavailable rise and set events

Severity: Medium

## Finding

`getRTSTime()` uses flags `100` and `-100` when an object never sets or never rises. `SpecificTimeMgr` treated every flag above `-1000` as a valid event. Next/previous rise and set actions therefore changed the date and selected a culmination as though a crossing existed. Today's rise and set actions also accepted these flags, as well as `30`/`40` statuses that indicate the requested event is not on the current date.

## Fix

Accept only event flags in the normal `0..50` range for rise/set navigation. The today actions additionally reject the corresponding no-rise (`30`) or no-set (`40`) status. Next/previous actions preserve the original date when the object has no such event and check the retried date before changing time. Transit navigation is unchanged.

## Validation

The regression test failed before the fix because the old `flag > -1000` condition accepted `-100`. After the fix, the status tests pass for normal, date-mismatch, circumpolar, and never-rises flags. The `testComputations` target passed, and the `stelMain` code containing `SpecificTimeMgr` compiled.
