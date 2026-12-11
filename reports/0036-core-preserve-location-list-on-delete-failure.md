# 0036 — Preserve the location list when deletion fails

[Patch](../patches/0036-core-preserve-location-list-on-delete-failure.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelLocationMgr::deleteUserLocation()` removed the entry from its in-memory map and notified the GUI before rewriting `user_locations.txt`. If the file could not be opened, the function returned false but the entry had already disappeared from the GUI; the saved record remained on disk and returned on restart.

Write the remaining user locations through `QSaveFile` and commit the replacement before changing the map. The target entry is omitted from the output without removing it from memory first. If opening, writing or committing fails, the map and original file remain intact. The GUI is notified only after the commit succeeds.

## Reproduction

A private Xvfb session started with a user location named `DeleteFixture`. The user location file was read-only and its parent directory could not create a replacement. Clicking Delete from list produced a file-open error. Filtering the list for `DeleteFixture` showed no result before this patch, although its record remained on disk. With the patch, the entry remained visible and the file was unchanged. The GUI frames were visually inspected. The helper also uses OCR on the list row to assert the result.

```bash
/usr/bin/python3 tests/runtime/location-delete-failure.py
/usr/bin/python3 tests/runtime/location-delete-failure.py --writable
```

The writable case verifies that successful deletion removes both the list entry and the file record. Both runtime cases pass. The full build and all 37 CTest executables pass. All 36 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Files

- `src/core/StelLocationMgr.cpp`

## Evidence

- [Build summary](../evidence/build.log)
- [CTest summary](../evidence/ctest.log)
- [Runtime results](../evidence/runtime-tests/location-delete-failure.log)

## Limit

The failure fixture exercises file-open failure. It does not force an error during writing or commit.
