# 0017 — Preserve hundredths in adaptive degree labels

[Patch](../patches/0017-core-preserve-adaptive-degree-label-precision.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`radToDmsStrAdapt()` uses the default conversion's carry threshold of 59.9 seconds despite displaying two decimals. Consequently, 59.92 seconds is formatted as the next minute. Its fractional-part test also loses hundredths through floating-point error: 1.01 seconds prints as 1 second.

Use the existing degree conversion with precision 2 and select the fractional format using rounded integer hundredths. Add six Qt rows and check each angle with both signs. Three positive-angle rows failed before the fix. This formatter is used by grid labels and landscape location displays. Four existing test expectations for exact integer seconds are updated from `59.00`/`40.00` to `59`/`40`, consistent with the adaptive formatter's other integer values.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testConversions.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.cpp)
- [src/tests/testConversions.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testConversions" testRadToDMSStrAdapt testAdaptiveDmsRounding
```

Evidence:

- [before-adaptive-dms-rounding.log](../evidence/runtime-tests/before-adaptive-dms-rounding.log)
- [after-adaptive-rounding.log](../evidence/runtime-tests/after-adaptive-rounding.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

Each new DMS row checks positive and negative angles. No visual label inspection was performed.
