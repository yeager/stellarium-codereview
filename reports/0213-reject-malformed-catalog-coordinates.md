# Reject malformed catalog coordinates

**Severity: Medium**

## Defect

`StelUtils::getDecAngle()` returns negative zero for invalid input. Catalog constructors that only inspect the returned angle therefore accept malformed coordinate strings as zero and mark the object initialized. Invalid declinations beyond ±90 degrees are also accepted by the Supernovae, Quasars and Pulsars loaders.

## Fix

Add an overload that reports parse success while preserving the existing API. Reject catalog entries with malformed RA/Dec or declinations outside ±90 degrees in the Novae, Supernovae, Quasars and Pulsars plugins.

## Validation

- `testGetDecAngleReportsParseStatus` distinguishes valid zero, malformed input and a rejected hour/hemisphere combination.
- `testConversions` passes with Qt 6.11.2.
- `Novae-static`, `Supernovae-static`, `Quasars-static` and `Pulsars-static` build successfully.
