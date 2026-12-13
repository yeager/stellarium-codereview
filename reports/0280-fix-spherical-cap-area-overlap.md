# Fix spherical-cap area overlap results

**Severity: Medium**

## Defect

`SphericalCap::relativeAreaOverlap()` is a public geometry helper. For partially overlapping caps, debug builds hit an unconditional `Q_ASSERT(0)`. Release builds continue through a formula explicitly marked as incorrect. A regression test using two hemispheres with perpendicular centers reproduced a result other than the analytic overlap fraction of 0.5. A zero-area point cap contained in a positive-area cap also reached a containment ratio with a zero denominator.

## Fix

Keep the exact containment and disjoint cases, including full-sky and zero-radius caps. For partial overlap, intersect the caps' existing octahedron polygons and divide the intersection area by the larger cap area. The cap contours use the existing polygon tessellation, so partial-overlap results are approximate.

## Validation

The analytic perpendicular-hemisphere regression failed before the fix and passed afterward. The regression also covers identical and distinct points, a point cap in either argument order, containment, full-sky containment, and opposite hemispheres. The full `testStelSphereGeometry` executable and its CTest target passed.
