# Allow numeric entry for all TUI date fields

**Severity: Medium**

## Defect

`TuiNodeDateTime` accepted digit keys only while the year field was selected. Numeric entry was ignored for month, day, hour, minute, and second, even though the editor's `setPart()` handles each field.

## Fix

Accept digit keys for whichever date field is selected.

## Validation

Added `numericInputEditsSelectedMonth`. Before the fix, digit entry in the month field was rejected. After the fix, the focused test and all 5 tests in `testTuiNodeDateTime` passed in the debug build.
