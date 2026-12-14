# Reject invalid binary DSO coordinates

**Severity: Medium**

## Defect

Binary DSO records were checked for stream completeness, but not for valid coordinates. A complete record containing NaN or infinite right ascension or declination reached `spheToRect()`. Debug builds could fail the unit-vector assertion; release builds could keep an object with invalid coordinates in the spatial index. Declinations outside the valid range could also produce an incorrect position.

## Fix

Validate that both coordinates are finite and declination is within ±90 degrees (stored in radians) before constructing the object's position. The loader reports an invalid or truncated record when it rejects one.

## Validation

Added unit coverage for finite coordinates, NaN, infinity, and out-of-range declination. `testNebulaCatalogRecords` built and passed (13/13).
