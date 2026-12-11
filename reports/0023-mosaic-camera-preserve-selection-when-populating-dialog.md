# 0023 — Preserve the selected camera when populating the dialog

[Patch](../patches/0023-mosaic-camera-preserve-selection-when-populating-dialog.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Opening the Mosaic Camera dialog overwrites a valid saved selection. With `currentCamera=DECam`, the module starts with DECam but the dialog's `setCameraNames()` unconditionally switches to the first camera, LSSTCam. The list also has no selected row and its controls remain disabled.

Keep the current camera if it occurs in the supplied list, otherwise use the first entry. Select the corresponding widget row, enable controls for a valid selection, and refresh the fields. An empty list clears the description and leaves controls disabled.

The full-application script confirms that the saved selection exists before opening the dialog, that the dialog becomes visible, and that DECam remains selected afterward. Before the fix, the last check failed. A separate harness compiles the production list-population method with real Qt list/browser widgets and a module/field-refresh stub: valid and stale selections failed before the fix; all three cases, including an empty list, pass afterward.

## Files

- [plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-dialog-list.py
python3 tests/runtime/mosaic-camera-runtime.py dialog-selection
```

Evidence:

- [before-mosaic-dialog-selection.log](../evidence/runtime-tests/before-mosaic-dialog-selection.log)
- [mosaic-dialog-selection.log](../evidence/runtime-tests/mosaic-dialog-selection.log)
- [before-mosaic-dialog-list.log](../evidence/runtime-tests/before-mosaic-dialog-list.log)
- [after-mosaic-dialog-list.log](../evidence/runtime-tests/after-mosaic-dialog-list.log)

The full series builds and all 35 test executables pass; see [CTest output](../evidence/ctest.log). All seven Mosaic Camera application scenarios passed.

## Limits

The harness checks the selected widget row, enabled state and signal blocking. It stubs the module and field-refresh method. The application test opens the real dialog, but no visual screenshot or numeric-field comparison was performed.
