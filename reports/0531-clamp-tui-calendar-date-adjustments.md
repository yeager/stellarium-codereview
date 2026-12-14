# Clamp TUI calendar date adjustments

**Severity: Medium**

## Defect

The Text User Interface builds a new date when incrementing the selected year or month. `StelUtils::getJDFromDate()` normalizes an invalid day into a later month. Stepping from 31 January to February therefore moves the date into March; stepping from 29 February to a non-leap year does the same. In 1582, a month step can also land in the Gregorian calendar gap and be interpreted as a Julian date.

## Fix

Clamp the day to the last day of the target month before converting it. For October 1582, map dates in the missing 5–14 range to October 4 when stepping backward or October 15 when stepping forward. Apply the same adjustment when entering a year numerically.

## Validation

The four new regression cases failed before the production change and pass with it. The complete `testTuiNodeDateTime` executable passes: 9 passed, 0 failed. It was built with Qt 6.11.2 and GCC 15.3.0 from the local source reconstruction through patch 0394; the TUI files are unchanged by patches after 0329.
