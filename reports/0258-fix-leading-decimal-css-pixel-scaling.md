# Fix leading-decimal CSS pixel scaling

**Severity: Low**

## Finding

GUI stylesheet scaling matched `[0-9.]+px`, which starts after the decimal point in valid CSS values such as `.5px`. At a scale of 2, the code scaled `5` and produced `.10px` instead of `1px`. The same pattern could match malformed multi-dot numeric text and trigger a debug assertion when conversion failed.

## Fix

Match complete CSS pixel numbers, including a leading decimal point, and skip invalid conversions without asserting. Keep the existing integer and fractional formatting behavior.

## Validation

- `testStelGuiStyle` passed all 4 QtTest entries with Qt 6.11.2 / GCC 15.3.0.
- CMake configured with `ENABLE_TESTING=ON` from the patch 0236 Git checkpoint with patches 0237–0258 applied in order.
- The full `stelMain` target built successfully.
- `git diff --check` passed.
