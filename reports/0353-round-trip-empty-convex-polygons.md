# Round-trip empty convex polygons

**Severity: Medium**

An empty `SphericalConvexPolygon` is a supported state, but its stream reader rebuilt it with the contour constructor. That constructor calls `updateBoundingCap()`, which asserts that the contour has more than two vertices. Serializing and reading an empty convex polygon therefore aborts Debug builds.

Return a default empty polygon for an empty contour. Reject non-empty contours with fewer than three vertices as corrupt before calling the constructor.

## Validation

- Regression test reproduced the failure: an empty polygon stream triggered the `contour.size()>2` assertion.
- Empty convex polygon stream round-trip now succeeds.
- A two-vertex serialized contour returns `ReadCorruptData`.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
