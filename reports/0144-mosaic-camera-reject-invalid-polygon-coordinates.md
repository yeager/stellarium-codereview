# Reject invalid Mosaic Camera polygon coordinates

## Finding

Mosaic Camera read each polygon coordinate pair with `QJsonValue::toDouble()` without validating the JSON types. Strings and `null` values convert to zero, so malformed camera data could silently move polygon vertices to the projection origin and distort the overlay.

## Change

Validate each polygon as an array of two-number coordinate pairs and require finite values. Skip an entire polygon when any point is invalid, preserving the existing polygon geometry instead of inserting substituted zero coordinates.

## Validation

Built the MosaicCamera static library and `testMosaicCamera` with Qt 6.11.2. Tests cover valid points, strings, null values, and wrong-length point arrays; all four checks passed. `git diff --check` passed.
