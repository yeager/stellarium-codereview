# Reject ISO dates outside the supported range

**Severity: Medium**

## Finding

The ISO date parser accepted any year representable as an `int` and passed it to Julian-day conversion. `-2147483648-01-01T00:00:00` therefore reached an expression that decrements the year, causing signed integer overflow. Other extreme dates produced Julian days outside Stellarium's supported range while the parser still reported success.

## Fix

Reject years outside a safe envelope before integer date arithmetic, then reject computed Julian days outside Stellarium's supported range.

## Validation

The regression test failed before the fix because the `INT_MIN` year was accepted (`ok` remained true). After the fix, the test rejects `INT_MIN`, `INT_MAX`, and years just beyond the supported Julian-day range. Built `testDates`; the focused regression and complete date test suite passed.
