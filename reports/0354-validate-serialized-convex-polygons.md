# Validate serialized convex polygons

**Severity: Medium**

The convex-polygon stream reader checked only contour length before constructing the polygon. It accepted zero or non-finite vertices and contours that were not valid convex spherical polygons. Such records produce invalid cached bounds or can trigger assertions in later geometry operations.

Before construction, require each vertex to be finite and normalized and validate the contour with `checkValidContour`. Invalid records set `ReadCorruptData` and return a null region.

## Validation

- Regression test failed before the fix: a contour containing a zero vector was accepted with stream status `Ok`.
- A valid convex-polygon stream round-trip retains its area.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
