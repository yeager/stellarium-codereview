# Serialize empty polygon contours safely

## Finding

`SubContour::toJSON()` replaced the final character in its output with `]` to remove a trailing comma. An empty contour has no final character, so the operation indexed an empty `QString`.

## Change

Return the valid empty JSON array `[]` when the contour contains no vertices.

## Validation

Built `testStelSphereGeometry` with Qt 6.11.2. The targeted `testOctahedronPolygon` test passed with the empty-contour serialization assertion.
