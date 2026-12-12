# Fall back to standard UTM zones outside Norway and Svalbard bands

**Severity: Medium**

## Finding

`utmZone()` entered the Norway or Svalbard special-band branch based only on latitude. Longitudes outside the special regions left the zone at 0 instead of using the normal UTM zone. For example, `(-1°, 60°)` returned zone 0 rather than zone 30, and `(45°, 75°)` returned 0 rather than zone 38. The zero zone also made automatic `geo2utm()` select an invalid central meridian.

## Change

Apply each special-band branch only when longitude is within its covered interval. Other coordinates in those latitude bands use the standard UTM zone calculation. Add regression checks for the Norway and Svalbard cases.

## Verification

- Before the fix, the Norway regression failed: actual zone 0, expected zone 30.
- Built `stelMain` and `testLocationDistance` with Qt 6.11.2 and GCC 15.3.0.
- All 14 `testLocationDistance` cases passed after the fix.
