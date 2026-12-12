# Round-trip convex polygon JSON

**Severity: Medium**

## Finding

`SphericalConvexPolygon::toQVariant()` flattened its contour into separate list elements, while `SphericalRegionP::loadFromQVariant()` expects the contour as one nested list. The resulting JSON could not be loaded back. Textured convex polygons also emitted a different tag and had no matching load branch.

## Change

Keep the convex contour nested in the serialized list. Emit the documented `TEXTURED_CONVEX_POLYGON` structure for textured polygons and add a loader that validates matching finite UV coordinate pairs.

## Verification

- Before the fix, the convex polygon round-trip regression failed with `invalid CONVEX_POLYGON description: one contour is required`.
- Built `stelMain` and `testStelSphereGeometry` with Qt 6.11.2 and GCC 15.3.0.
- All 34 `testStelSphereGeometry` cases passed. The new regression checks round-trip area and textured UV coordinates.
