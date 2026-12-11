# 0031 — Use haversine for nearby location distances

[Patch](../patches/0031-core-use-haversine-for-nearby-locations.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Patch 0029 clamps the spherical-law-of-cosines result when rounding pushes it outside the valid range. That removes NaN, but it does not prevent cancellation when points are close. At latitude −67.86° and longitude 18°, the same coordinate pair can still return 0.027976° rather than zero. This also distorts short distances used by nearby-location filtering and ArchaeoLines.

Replace the angular-distance calculation with the haversine formula. It uses coordinate differences directly, preserving precision for nearby points. Clamp the haversine value to [0,1] before taking the inverse sine to cover rounding at the endpoints. Extend the existing location-distance test with identical and nearby points.

The new test fails with patches 0001–0030 because identical coordinates report 0.027976°. It passes with this patch. The full build and all 37 test executables pass.

## Files

- [src/core/StelLocation.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelLocation.cpp)
- `src/tests/testLocationDistance.cpp` (introduced by patch 0029)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLocationDistance"
```

Evidence:

- [Before: nonzero distance for the same point](../evidence/runtime-tests/before-nearby-location-distance.log)
- [After: regression test passes](../evidence/runtime-tests/after-nearby-location-distance.log)
- [Full test suite](../evidence/ctest.log)

All 31 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The regression calls the distance function directly; it does not exercise each caller's UI behavior. The input coordinates are float values, matching the function's interface.
