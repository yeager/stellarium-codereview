# 0025 — Refresh the camera dialog when shown

[Patch](../patches/0025-mosaic-camera-refresh-dialog-when-shown.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

The dialog is created once. Camera changes made while it is hidden update the module but not the cached camera name or widget values. Reopening it displays the previous camera. Edits then target that previous camera, not the camera selected in the module.

The application test opens the dialog on LSSTCam, hides it, selects DECam, sets DECam's rotation to 25 degrees, and reopens the dialog. It enters 30 degrees in the visible rotation field. Before the fix, DECam remains at 25 degrees and LSSTCam changes to 30 degrees. This is a wrong-object edit, not just stale display text.

Refresh the list and fields from the module when `StelDialog::visibleChanged(true)` is emitted. The existing list-population method preserves the selected camera, synchronizes the widget row and refreshes the values. The test now leaves LSSTCam at zero and changes DECam to 30 degrees.

A separate captured frame before the fix showed LSSTCam with zero-valued fields even though the module selected DECam with RA 90 degrees, declination 12 degrees and rotation 25 degrees. The after-fix frame shows DECam, RA 6h, declination +12 degrees and rotation 25 degrees. The captured fixture used a fixed test location and date.

## Files

- [plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
/usr/bin/python3 tests/runtime/mosaic-dialog-input.py
python3 tests/runtime/mosaic-camera-runtime.py dialog-reopen
```

The input helper starts a private Xvfb server, opens the real dialog and sends an edit with XTest. It does not use the normal desktop. The recorded fixture uses a 1024×768 window and default font size. `python3-xlib` is required. Input coordinates can be overridden with `STELLARIUM_ROTATION_X` and `STELLARIUM_ROTATION_Y` if the dialog layout differs.

Evidence:

- [Before: edit changes LSSTCam instead of DECam](../evidence/runtime-tests/before-mosaic-dialog-input.log)
- [After: DECam changes and LSSTCam stays unchanged](../evidence/runtime-tests/mosaic-dialog-input.log)
- [Reopen scenario](../evidence/runtime-tests/mosaic-dialog-reopen.log)
- [Full test suite](../evidence/ctest.log)

The full build and all 35 test executables pass. All eight general Mosaic Camera application scenarios pass, as does the separate input scenario. All 25 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Limits

The input test uses coordinates from the recorded fixture and may require adjustment for another font or layout. The before/after captured frames were inspected for this dialog case; screenshots are not included in the repository. This does not constitute a visual audit of other dialogs or rendering paths.
