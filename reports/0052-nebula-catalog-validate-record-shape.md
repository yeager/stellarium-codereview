# Validate DSO catalog records before conversion

## Finding

`NebulaMgr::convertDSOCatalog()` read fields 0 through 44 without checking the split record length. In sexagesimal mode it also read three RA and Dec components without verifying that each coordinate had three components. A truncated row or incomplete coordinate could trigger an out-of-range access while converting a DSO catalog.

## Change

Reject records unless they have exactly 45 fields. In sexagesimal mode, also require three components for both coordinates before indexing them. Decimal-coordinate records retain the existing conversion path.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testNebulaCatalogRecords -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testNebulaCatalogRecords` — 8 passed, including incomplete field-count and coordinate cases.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 42/42 passed.

No screenshot applies to this catalog parser failure.
