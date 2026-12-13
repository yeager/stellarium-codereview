# Handle descending calendar intervals

**Severity: Medium**

## Defect

Maya and Aztec `*OnOrBefore()` functions pass descending bounds to `Calendar::modInterval(int, ...)`. The implementation passed the negative interval width to `imod()`, which expects a positive modulus. This returned dates from the wrong cycle. For example, asking for the Haab date at RD 764652 on or before RD 764653 returned RD 764287, 365 days too early.

## Fix

Handle descending bounds by subtracting the positive modulo distance from the upper bound. Ascending interval behavior is unchanged.

## Validation

The regression failed before the fix: the Haab lookup returned 764287 instead of 764652. Added coverage for Maya and Aztec day and calendar-round lookups using descending intervals. Built `testCalendars`; all 16 tests passed.
