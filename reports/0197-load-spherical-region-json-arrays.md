# Load spherical region JSON arrays

**Severity: Medium**

## Finding

`SphericalRegion::toJSON()` writes tagged JSON arrays, but `SphericalRegionP::loadFromJson()` converted every parsed document to a map before loading it. Array roots became empty maps and failed with a missing-contours error, so the public JSON writer and reader could not round-trip.

## Change

Dispatch parsed array roots to `loadFromQVariant(list)` and keep object roots on the existing map path. Add round-trip checks for convex polygon and point JSON.

## Verification

- Before the fix, `testLoadJsonArrayRoot` failed with `missing sky contours description required for Spherical Geometry elements`.
- Built `stelMain` and `testStelSphereGeometry` with Qt 6.11.2 and GCC 15.3.0.
- All 36 `testStelSphereGeometry` cases passed after the fix.
