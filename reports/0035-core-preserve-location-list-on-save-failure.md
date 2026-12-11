# 0035 — Preserve the location list when saving fails

[Patch](../patches/0035-core-preserve-location-list-on-save-failure.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocationMgr::saveUserLocation()` inserted a location into the in-memory list and emitted `locationListChanged()` before opening the user location file. If the file could not be opened, the function returned false but the dialog showed the unsaved location as a saved entry. `LocationDialog::addCurrentLocationToList()` ignored the failure and disabled its Add button.

Write and flush the location record before changing the in-memory list. When saving fails, the dialog remains in edit mode so the user can retry. A failed write now returns false without announcing a new location.

## Reproduction

A private Xvfb session used a directory at `data/user_locations.txt`, preventing the file from being opened for append. In the English Location dialog, entering `failedsave` and clicking Add to list produced a file-open error. Before the fix, the entry appeared in the list and the Add button was disabled. After the fix, the entry did not appear and the Add button remained enabled. Both dialog states were visually inspected in the 1024×768 fixture. The helper below reproduces the failed-save path and checks the application exits normally; its automated assertions do not inspect GUI pixels.

```bash
/usr/bin/python3 tests/runtime/location-save-failure.py
```

The full build and all 37 CTest executables pass. All 35 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Files

- `src/core/StelLocationMgr.cpp`
- `src/gui/LocationDialog.cpp`

## Evidence

- [Build summary](../evidence/build.log)
- [CTest summary](../evidence/ctest.log)
- [Runtime result](../evidence/runtime-tests/location-save-failure.log)

## Limit

The fixture exercises file-open failure. It does not force a partial write or test recovery from disk exhaustion.
