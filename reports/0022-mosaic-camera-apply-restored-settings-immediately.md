# 0022 — Apply Mosaic Camera defaults immediately

[Patch](../patches/0022-mosaic-camera-apply-restored-settings-immediately.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`restoreDefaults()` removes saved settings and reloads camera files, but does not apply the default overlay/toolbar flags to the running module. With the overlay enabled and toolbar button hidden, the module retains both nondefault states after restoration.

Reload settings after rebuilding the camera map, then select the first camera if available. The application test reproduces the stale overlay flag before the fix and checks both default flags afterward.

## Files

- [plugins/MosaicCamera/src/MosaicCamera.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/MosaicCamera.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-camera-runtime.py restore-flags
```

Evidence:

- [before-mosaic-restore-flags.log](../evidence/runtime-tests/before-mosaic-restore-flags.log)
- [mosaic-restore-flags.log](../evidence/runtime-tests/mosaic-restore-flags.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The test calls the module restore slot directly, not the dialog confirmation button.
