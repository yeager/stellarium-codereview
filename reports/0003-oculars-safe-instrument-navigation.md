# 0003 — Fix instrument navigation and eyepiece selection

[Patch](../patches/0003-oculars-safe-instrument-navigation.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

With no cameras, decrement changes the selected index from -1 to -2 and emits `selectedCCDChanged`. The panel then reads outside the list. An application run reproduced the crash; the GDB stack reaches `OcularsGuiPanel::updateCcdControls()` through `selectedCCDChanged`.

The eyepiece selection condition `telescopes.count() >= 0` is always true, allowing a regular eyepiece without a telescope. The next/previous handlers also increment the index when attempting to reject a selection and can select index 0 in an empty telescope list.

Return immediately when navigating an empty list. Route next/previous eyepiece selection through the validated selection function. Reject regular eyepieces without a telescope and preserve the previous selection. Binoculars remain selectable.

## Files

- [plugins/Oculars/src/Oculars.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/Oculars.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-selection.py
python3 tests/runtime/oculars-runtime.py empty-ccd-navigation missing-telescope-selection
```

Evidence:

- [before-unit.log](../evidence/runtime-tests/before-unit.log)
- [after-unit.log](../evidence/runtime-tests/after-unit.log)
- [before-empty-ccd-navigation-gdb.log](../evidence/runtime-tests/before-empty-ccd-navigation-gdb.log)
- [empty-ccd-navigation.log](../evidence/runtime-tests/empty-ccd-navigation.log)
- [missing-telescope-selection.log](../evidence/runtime-tests/missing-telescope-selection.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The selection unit test uses production function bodies with Qt lists and instrument/signal stubs. Application scenarios exercise the panel callbacks.
