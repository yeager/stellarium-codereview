# Reject invalid sky image polygons

**Severity: Medium**

## Defect

Sky image loading validated coordinate values but relied on `Q_ASSERT(pol->checkValid())` for contour validity. A self-crossing quadrilateral in `worldCoords` caused a Debug build to abort. Release builds accepted it and rendered invalid geometry.

## Reproduction

Load a sky image tile with this polygon, with or without matching texture coordinates:

```json
"worldCoords": [[[350, -10], [10, 10], [10, -10], [350, 10]]]
```

The regression test failed before the fix in the Release build because loading did not throw. The assertion in Debug builds also rejected the contour by aborting the process.

## Fix

Validate the contour during parsing and report invalid geometry as a descriptor error before constructing either polygon type.

## Validation

- Build `stelMain` and `testStelSkyImageTile` — passed.
- `testStelSkyImageTile` — passed, including invalid textured and untextured contour cases.
- Re-ran the regression test without the fix — failed because no exception was raised.
