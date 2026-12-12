# Reject trailing text in DMS conversion

## Finding

`StelUtils::dmsStrToRad` used an unanchored regular expression. It accepted a valid DMS prefix and ignored trailing characters. For example, `+1d0'0"trailing` returned one degree instead of the invalid-input result.

## Fix

Require the DMS expression to match the complete input string.

## Validation

Added the trailing-text case to `testDMSStrToRad`. It failed before the fix and passed afterward. The focused Qt test reports 3 passed, 0 failed.
