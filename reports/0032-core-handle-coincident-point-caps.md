# 0032 — Handle coincident zero-radius spherical caps

[Patch](../patches/0032-core-handle-coincident-point-caps.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`SphericalCap::relativeDiameterOverlap()` returns a diameter ratio when one cap contains the other. Two coincident zero-radius caps contain each other, so that ratio is zero divided by zero and the function returns NaN. The overlap value is used when grouping spherical regions.

Return full overlap for two intersecting zero-radius caps before calculating the ratio. Distinct point caps still return zero through the existing intersection check. Add both cases to the sphere-geometry test.

The new test fails on the preceding series: coincident point caps produce NaN instead of 1. It passes with this patch. The full build and all 37 test executables pass.

## Files

- [src/core/StelSphereGeometry.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelSphereGeometry.cpp)
- [src/tests/testStelSphereGeometry.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testStelSphereGeometry.cpp)
- [src/tests/testStelSphereGeometry.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testStelSphereGeometry.hpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelSphereGeometry" testZeroRadiusOverlap
```

Evidence:

- [Before: NaN overlap](../evidence/runtime-tests/before-point-cap-overlap.log)
- [After: both cases pass](../evidence/runtime-tests/after-point-cap-overlap.log)
- [Full test suite](../evidence/ctest.log)

All 32 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The regression calls the geometry function directly under Qt 6. The region-grouping caller is compiled only with Qt 5 in this source, so this run does not exercise that caller or a sky-rendering path.
