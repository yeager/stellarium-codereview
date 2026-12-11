# 0004 — Guard rotation without a camera

[Patch](../patches/0004-oculars-guard-rotation-without-camera.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`rotateCCD()` and `rotatePrism()` read `ccds[selectedCCDIndex]` before checking the pointer. With no camera selected, the index is -1. The Qt test reproduces a list assertion before the fix.

Check the index before reading the list. Application tests with an empty camera list pass after the fix.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-selection.py
python3 tests/runtime/oculars-runtime.py empty-ccd-rotation
```

Evidence:

- [before-unit.log](../evidence/runtime-tests/before-unit.log)
- [after-unit.log](../evidence/runtime-tests/after-unit.log)
- [empty-ccd-rotation.log](../evidence/runtime-tests/empty-ccd-rotation.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The unit test includes an out-of-range positive index. The application scenario covers an empty camera list.
