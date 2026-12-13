# Reject impossible CLI dates

**Severity: Medium**

## Defect

The `--sky-date` parser checked only the input shape. Impossible dates such as `2024-02-30` and month 13 were accepted, then normalized by `getJDFromDate()` to a different calendar date. Stellarium could therefore show a sky for a date other than the one requested.

## Fix

Validate month and day against the month length, using Julian leap years through 1582 and Gregorian leap years from 1583 onward.

## Validation

Added regressions for invalid month/day values, a non-leap February 29, a valid Gregorian leap day, and a valid negative-year Julian leap day. The invalid-date test failed before the fix. Built `stelMain` and `testCLIDate`; all four test entries passed.
