# 0020 — Handle empty Mosaic Camera lists

[Patch](../patches/0020-mosaic-camera-handle-empty-camera-lists.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

With an empty, missing, or invalid `camera_order.json` in an existing user directory, the module has no cameras. `nextCamera()` and `previousCamera()` take a remainder with a zero divisor. All three application cases reproduced exit code 136 during navigation.

Return before empty-list navigation, guard the first-camera selections during initialization/default restoration, and ignore view-to-camera requests without a valid camera. These guards preserve an empty selection instead of inventing a camera entry.

## Files

- [plugins/MosaicCamera/src/MosaicCamera.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/MosaicCamera.cpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-camera-runtime.py empty-order missing-order invalid-order-json
```

Evidence:

- [before-mosaic-empty-order.log](../evidence/runtime-tests/before-mosaic-empty-order.log)
- [before-mosaic-missing-order.log](../evidence/runtime-tests/before-mosaic-missing-order.log)
- [before-mosaic-invalid-order-json.log](../evidence/runtime-tests/before-mosaic-invalid-order-json.log)
- [mosaic-empty-order.log](../evidence/runtime-tests/mosaic-empty-order.log)
- [mosaic-missing-order.log](../evidence/runtime-tests/mosaic-missing-order.log)
- [mosaic-invalid-order-json.log](../evidence/runtime-tests/mosaic-invalid-order-json.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

Application tests call module actions from script. Empty-list dialog rendering is not visually checked.
