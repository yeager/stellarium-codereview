# Reject out-of-range DMS components

## Finding

The location angle parser accepted minute and second fields greater than or equal to 60. For example, `12°60'` was converted to 13.0 degrees, although it is not a valid DMS coordinate.

## Fix

Reject DMS values when either supplied minutes or seconds are 60 or greater.

## Validation

The regression failed before the change on `12°60'`. Built and ran `testLocationDistance` after the fix: 10 passed, 0 failed. Cases cover 60 minutes and 60 seconds.
