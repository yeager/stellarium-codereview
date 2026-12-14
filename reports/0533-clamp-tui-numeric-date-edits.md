# Clamp numeric TUI date edits

**Severity: Medium**

## Defect

Numeric editing of a month or day bypasses the month-end handling added for year and month stepping. Entering February while the date is January 31 normalizes into March. Entering day 31 in February also normalizes into March, and entering a day in the missing October 5–14 range in 1582 can produce October 20.

## Fix

After numeric edits to year, month, or day, clamp the day to the valid range for the selected month. Map dates in the Gregorian cutover gap to October 4 or 15 based on the edit direction.

## Validation

All three new regression tests fail before the change. With the patch, all 12 `testTuiNodeDateTime` cases pass. The target was built with Qt 6.11.2 and GCC 15.3.0 from the local source reconstruction through patch 0394; later patches do not modify these TUI files.
