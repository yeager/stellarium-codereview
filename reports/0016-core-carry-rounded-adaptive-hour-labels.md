# 0016 — Carry rounded seconds in adaptive hour labels

[Patch](../patches/0016-core-carry-rounded-adaptive-hour-labels.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`radToHmsStrAdapt()` adds a small offset before formatting seconds but does not propagate display rounding into the minutes or hours. An angle representing 59.96 seconds prints `0h0m60.0s`; 23h59m59.96s prints `23h59m60.0s`. These strings are used for grid labels.

Round to the displayed tenth of a second, propagate carries, wrap at 24 hours, and decide whether to show fractional seconds from the rounded value. Add eight Qt test rows covering minute/hour/day carries, values before a carry, whole/fractional seconds, and negative angles near zero. Four of the initial six rows failed before the fix.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testConversions.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.cpp)
- [src/tests/testConversions.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testConversions" testRadToHMSStrAdapt testAdaptiveHmsRounding
```

Evidence:

- [before-adaptive-hms-rounding.log](../evidence/runtime-tests/before-adaptive-hms-rounding.log)
- [after-adaptive-rounding.log](../evidence/runtime-tests/after-adaptive-rounding.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The production formatter is tested directly. Grid labels have not been visually inspected.
