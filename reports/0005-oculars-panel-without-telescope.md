# 0005 — Handle panel updates without a telescope

[Patch](../patches/0005-oculars-panel-without-telescope.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Selecting binoculars with an empty telescope list calls `updateTelescopeControls()`, which unconditionally indexes that list. An application test reproduced a crash.

Hide the telescope controls and update the panel position when no valid telescope is selected.

## Files

- [plugins/Oculars/src/gui/OcularsGuiPanel.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/Oculars/src/gui/OcularsGuiPanel.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/oculars-runtime.py missing-telescope-selection
```

Evidence:

- [missing-telescope-selection.log](../evidence/runtime-tests/missing-telescope-selection.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The test selects binoculars without telescopes and checks the resulting callbacks. It does not inspect the panel visually.
