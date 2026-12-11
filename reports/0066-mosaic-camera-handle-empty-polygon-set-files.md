# Handle empty Mosaic Camera polygon-set files

## Defect

`readPolygonSetsFromJson()` continues after a file-open failure or invalid JSON produces an empty array, then reads `jsonArray[0]` as the camera metadata object. A missing, empty, malformed, or non-array file can trigger an out-of-range access while the plugin loads camera data.

## Change

Check that the parsed array contains an object at index 0 before iterating or reading camera metadata. Invalid files are skipped with a warning.

## Verification

- `cmake --build /tmp/stellarium-review-build --target testMosaicCamera -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testMosaicCamera$' --output-on-failure` passed.
- The test covers empty arrays, arrays with a non-object first element, and valid metadata. The loader uses the tested guard before accessing index 0.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 46 test executables.
