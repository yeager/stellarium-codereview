# 0029 — Clamp the location distance cosine

[Patch](../patches/0029-core-clamp-location-angular-distance.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocation::distanceDegrees()` passes a floating-point cosine directly to `acos()`. Rounding can make the cosine slightly greater than one even when the two coordinates are identical. At longitude 144.38°, latitude −88.92°, the function returns NaN instead of zero. The result is used by nearby-location filtering and ArchaeoLines distance calculations.

Clamp the cosine to the valid range before calling `acos()`. Add a Qt regression test with identical coordinates and register it with CTest.

The new test fails on the original implementation because the distance is nonfinite. It passes with the clamp. The full build and all 37 test executables pass.

## Files

- [src/core/StelLocation.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelLocation.cpp)
- [src/CMakeLists.txt](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/CMakeLists.txt)
- `src/tests/testLocationDistance.cpp` (new test)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testLocationDistance"
```

Evidence:

- [Before: nonfinite distance](../evidence/runtime-tests/before-location-distance.log)
- [After: zero distance](../evidence/runtime-tests/after-location-distance.log)
- [Full test suite](../evidence/ctest.log)

All 29 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The regression tests the distance function directly. It does not exercise every caller's UI behavior.
