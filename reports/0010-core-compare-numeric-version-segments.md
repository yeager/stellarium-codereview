# 0010 — Compare numeric version segments

[Patch](../patches/0010-core-compare-numeric-version-segments.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

The old comparison packs version numbers as `major*1000 + minor*100 + patch`. This makes `26.9.100` equal to `26.10.0` and `1.10.0` equal to `2.0.0`. The function is used for update checks and catalogue/configuration compatibility checks.

Compare normalized `QVersionNumber` values and return -1, 0, or 1. Extend the existing Qt test with multi-digit minor/patch values, equivalent trailing zeros, a single segment, and four segments. The first new case failed before the fix: `26.9.100` versus `26.10.0` returned 0 instead of -1.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testComparisons.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComparisons.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testComparisons" testVersions
```

Evidence:

- [before-core-version-comparison.log](../evidence/runtime-tests/before-core-version-comparison.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
