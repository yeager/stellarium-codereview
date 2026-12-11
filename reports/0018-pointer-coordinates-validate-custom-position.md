# 0018 — Validate Pointer Coordinates custom positions

[Patch](../patches/0018-pointer-coordinates-validate-custom-position.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`loadConfiguration()` splits `custom_coordinates` and reads elements 0 and 1 without checking the list size. A configuration containing only `custom_coordinates=10` reproduced an application startup abort (`std::bad_alloc` following the invalid list access).

Read either a comma-separated string or a `QStringList`, require exactly two valid integers, and otherwise use the existing default position `(1,1)`. Valid negative coordinates remain accepted. The loader does not overwrite the user's saved value.

The extracted loader is compiled against Qt `QSettings` with minimal module stubs. Nine cases cover string/list pairs, missing/empty components, nonnumeric/overflowing values, extra components, and a valid negative coordinate. All pass after the fix. In the actual application, an unquoted INI pair already worked before the fix; it is retained as a compatibility check rather than claimed as a reproduced startup bug.

## Files

- [plugins/PointerCoordinates/src/PointerCoordinates.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/PointerCoordinates/src/PointerCoordinates.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/pointer-config-unit.py
python3 tests/runtime/pointer-config-runtime.py
```

Evidence:

- [before-pointer-config-unit.log](../evidence/runtime-tests/before-pointer-config-unit.log)
- [after-pointer-config-unit.log](../evidence/runtime-tests/after-pointer-config-unit.log)
- [before-pointer-config-single-coordinate.log](../evidence/runtime-tests/before-pointer-config-single-coordinate.log)
- [pointer-config-single-coordinate.log](../evidence/runtime-tests/pointer-config-single-coordinate.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The loader test uses production code with Qt settings and minimal module stubs. Separate application tests cover startup and a short render-loop wait.
