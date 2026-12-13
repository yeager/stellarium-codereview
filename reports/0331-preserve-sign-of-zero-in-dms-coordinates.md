# Preserve the sign of zero in DMS coordinates

**Severity: Medium**

## Defect

The DMS parser determined direction by comparing the parsed degree value with zero. A coordinate such as `-0°30'` parses to negative zero, which compares equal to zero; its minutes were therefore added as positive. This placed locations on the wrong side of the equator or prime meridian, by up to one degree.

## Fix

Use the parsed degree value's sign bit when applying minutes and seconds.

## Validation

The regression failed before the fix for `-0°30'`. Built `testLocationDistance`; all 15 tests passed after the fix.
