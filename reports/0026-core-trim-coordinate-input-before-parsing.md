# 0026 — Trim coordinate input before parsing

[Patch](../patches/0026-core-trim-coordinate-input-before-parsing.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`getDecAngle()` accepts whitespace after some angle forms but rejects it after compass suffixes. It also rejects whitespace before an explicit sign. Callers such as the CLI pass the supplied string through unchanged, so these failures silently become a zero angle.

In the running application, `--latitude "59N " --longitude "18E "` selects latitude 0 and longitude 0 rather than 59 and 18. The process exits successfully. A plain `59N`/`18E` pair works. Padded south/west and signed-degree inputs also produce zero coordinates before the fix.

Trim only surrounding whitespace before either regular-expression implementation matches the input. Internal angle syntax, compass sign rules, invalid-input handling and the public API are unchanged. Add six inputs to the existing coordinate conversion regression test.

Before the fix, the first added unit check (`59N `) returns zero radians. Four of five CLI scenarios fail. After the fix, the conversion test and all five application scenarios pass, including negative values and mixed spaces/tabs.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testConversions.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testConversions" testStringCoordinateToRad
python3 tests/runtime/cli-coordinate-whitespace.py
```

The application helper passes each coordinate as a separate CLI argument, reads the actual observer location through the scripting API, and checks its latitude and longitude. It treats script failures as test failures even when Stellarium exits with code zero. Each run uses a temporary user directory under Xvfb.

Evidence:

- [Before: conversion regression failure](../evidence/runtime-tests/before-angle-whitespace.log)
- [After: conversion regression passes](../evidence/runtime-tests/after-angle-whitespace.log)
- [Before: trailing spaces produce zero coordinates](../evidence/runtime-tests/before-cli-coordinate-trailing-space.log)
- [After: trailing spaces preserve the coordinates](../evidence/runtime-tests/cli-coordinate-trailing-space.log)
- [Before: whitespace around signed values](../evidence/runtime-tests/before-cli-coordinate-signed-whitespace.log)
- [After: whitespace around signed values](../evidence/runtime-tests/cli-coordinate-signed-whitespace.log)
- [Full test suite](../evidence/ctest.log)

The full build and all 35 test executables pass. All 26 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

Validation used Qt 6.11.2. The legacy `QRegExp` branch is updated consistently but was not compiled in this environment. No visual inspection was needed for this parser change.
