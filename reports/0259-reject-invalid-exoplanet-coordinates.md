# Reject invalid exoplanet coordinates

**Severity: Low**

## Finding

The exoplanet catalog parser called `StelUtils::getDecAngle()` without checking its parse result. Invalid or missing RA/Dec text therefore became zero radians and the record was accepted at the origin. Parsed declinations outside the celestial range were accepted as well.

## Fix

Check both parse results and require finite RA in `[0, 2π]` and finite declination in `[-π/2, π/2]` before constructing the object's position. Invalid records remain uninitialized and are skipped by the catalog loader.

## Validation

Built `Exoplanets-static`, `testExoplanetCoordinates`, and `testExoplanetUpdateSchedule` with Qt 6.11.2 and GCC 15.3.0. Both tests passed. `git diff --check` passed.
