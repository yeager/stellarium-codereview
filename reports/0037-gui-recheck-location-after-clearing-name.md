# 0037 — Recheck save eligibility after clearing a location name

[Patch](../patches/0037-gui-recheck-location-after-clearing-name.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

When a user edits the coordinates or elevation of a saved location, `LocationDialog::reportEdit()` checks whether the existing location ID can be saved. If that ID already exists, it clears the city name to create a new location. The function then uses the old `canSave` result, leaving Add to list disabled until another edit occurs.

Recheck `canSaveUserLocation()` after clearing the name and rebuilding the location from the fields. The Add button then reflects the new location ID immediately.

## Reproduction

A private Xvfb session started at Paris. Clicking the elevation control cleared the saved city name. Before the fix, Add to list stayed disabled and clicking it left `user_locations.txt` empty. After the fix, Add to list was enabled and the same click wrote one location record. The dialog states were visually inspected in a 1024×768 English interface.

```bash
/usr/bin/python3 tests/runtime/location-edit-save.py
```

The helper performs the edit and save in the real dialog and checks the new file record. The full build and all 37 CTest executables pass. All 37 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Files

- `src/gui/LocationDialog.cpp`

## Evidence

- [Build summary](../evidence/build.log)
- [CTest summary](../evidence/ctest.log)
- [Runtime result](../evidence/runtime-tests/location-edit-save.log)

## Limit

The fixture checks one elevation edit of a saved Earth location. It does not check every field or location type.
