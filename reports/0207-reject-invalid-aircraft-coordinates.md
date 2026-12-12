# Reject invalid aircraft coordinates

**Severity: Low**

## Finding

The Planes feed parser converted latitude and longitude with `toDouble()` without checking their JSON type or geographic ranges. Invalid strings defaulted to zero, while out-of-range values could create aircraft at impossible locations.

## Change

Accept only finite numeric coordinates within latitude `[-90, 90]` and longitude `[-180, 180]`. Skip feed records with invalid coordinates and add parser tests for boundary, out-of-range, and non-numeric inputs.

## Verification

- Before the fix, the regression for latitude `90.01°` was accepted.
- Built `Planes-static` and `testAircraftCoordinates` with Qt 6.11.2 and GCC 15.3.0.
- All three `testAircraftCoordinates` cases passed after the fix.
