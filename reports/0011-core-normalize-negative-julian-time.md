# 0011 — Convert negative Julian days to valid clock times

[Patch](../patches/0011-core-normalize-negative-julian-time.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`jdFractionToQTime(-0.75)` uses the signed remainder of `jd + 0.5`, producing hour -6 and an invalid `QTime`. The time of day should be 18:00.

Use the existing nonnegative modulo helper. Add a Qt test covering negative days, a large negative day, midnight, and a positive reference date. The original implementation fails the first assertion. This is a utility-level regression test, not an application UI reproduction.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testDates.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testDates.cpp)
- [src/tests/testDates.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testDates.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testDates" testNegativeJulianTime
```

Evidence:

- [before-negative-julian-time.log](../evidence/runtime-tests/before-negative-julian-time.log)
- [after-date-boundaries.log](../evidence/runtime-tests/after-date-boundaries.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
