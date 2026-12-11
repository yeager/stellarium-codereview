# 0024 — Guard dialog updates while replacing the camera list

[Patch](../patches/0024-mosaic-camera-guard-dialog-updates-during-list-replacement.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

Restoring defaults with an empty Mosaic Camera dialog open causes a segmentation fault. The module rebuilds the camera map and selects LSSTCam before the dialog's list is repopulated. `updateDialogFields()` calls `.first()` on an empty `findItems()` result. GDB identifies `MosaicCameraDialog::updateDialogFields()` as the crashing frame.

Use row -1 when the widget search has no match. The rest of the field update and signal unblocking can complete while the list is being replaced.

The application scenario starts with an empty camera-order file, opens the real dialog through its action property, and invokes the module's restore slot. Before the fix it exited with SIGSEGV. After the fix it selects LSSTCam and leaves the dialog visible.

## Files

- [plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/plugins/MosaicCamera/src/gui/MosaicCameraDialog.cpp)

## Reproduction and validation

See [test setup](../TESTING.md). Apply preceding patches before testing this patch in isolation.

```bash
python3 tests/runtime/mosaic-camera-runtime.py empty-dialog-restore
```

Evidence:

- [before-mosaic-empty-dialog-restore.log](../evidence/runtime-tests/before-mosaic-empty-dialog-restore.log)
- [before-mosaic-empty-dialog-gdb.log](../evidence/runtime-tests/before-mosaic-empty-dialog-gdb.log)
- [mosaic-empty-dialog-restore.log](../evidence/runtime-tests/mosaic-empty-dialog-restore.log)

The full series builds and all 35 test executables pass; see [CTest output](../evidence/ctest.log). All seven Mosaic Camera application scenarios passed.

## Limits

The test invokes the module restore slot directly while the real dialog is visible. It does not automate the confirmation button or inspect the rendered fields.
