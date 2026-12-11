# 0021 — Replace a stale saved Mosaic Camera selection

[Patch](../patches/0021-mosaic-camera-replace-stale-saved-selection.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

A nonempty saved camera name bypasses the startup fallback even if that camera no longer exists. The application test with `currentCamera=RemovedCamera` fails to select the first available camera.

Validate the saved name against the loaded camera map. Select the first available camera when the saved name is invalid, or clear the selection when the camera list is empty.

## Files

- [plugins/MosaicCamera/src/MosaicCamera.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/MosaicCamera.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-camera-runtime.py stale-camera
```

Evidence:

- [before-mosaic-stale-camera.log](../evidence/runtime-tests/before-mosaic-stale-camera.log)
- [mosaic-stale-camera.log](../evidence/runtime-tests/mosaic-stale-camera.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
