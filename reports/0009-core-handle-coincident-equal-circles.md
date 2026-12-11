# 0009 — Handle coincident circles with equal radii

[Patch](../patches/0009-core-handle-coincident-equal-circles.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`circlesIntersectionArea(1, 1, 0)` bypasses the strict containment branch and divides by zero in the partial-overlap formula. The result is NaN, which also propagates to the solar-visibility calculation for equal apparent radii and coincident centers.

Include the containment boundary with `<=`. Add a Qt regression test covering equal coincident circles, full solar coverage, unequal nested circles, internal/external tangency, and partial overlap. The new test failed on the original code with an actual result of NaN.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testComputations.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComputations.hpp)
- [src/tests/testComputations.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComputations.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testComputations" testCircleIntersection
```

Evidence:

- [before-core-circle-intersection.log](../evidence/runtime-tests/before-core-circle-intersection.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
