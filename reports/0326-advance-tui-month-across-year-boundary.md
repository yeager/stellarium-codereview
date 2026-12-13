# Advance TUI months across year boundaries

**Severity: Medium**

## Defect

The Text User Interface date editor wrapped December to January and January to December without changing the year. Stepping one month forward from December 2025 therefore produced January 2025; stepping backward from January 2026 produced December 2026.

## Fix

Adjust the year when the month step crosses either end of the calendar year.

## Validation

Added `monthStepChangesYearAtBoundary` for both directions. Before the fix, the December-to-January case failed because the result year remained 2025. After the fix, the focused test and all 4 tests in `testTuiNodeDateTime` passed in the debug build.
