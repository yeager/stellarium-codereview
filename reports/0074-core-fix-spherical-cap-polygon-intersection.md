# Fix spherical cap and convex polygon intersection

## Defect

`SphericalCap::intersectsConvexContour()` inferred intersection by checking whether the cap intersected each polygon half-space independently. Those checks do not prove that the cap intersects the polygon. A cap outside a square was reported as intersecting it. A cap wholly contained inside a polygon, with no polygon vertex inside the cap, was also missed.

## Change

Return true when a polygon vertex lies in the cap, when the cap center lies in the convex polygon, or when the cap clips any polygon edge. Return false for contours with fewer than three vertices. The triangle path uses the same implementation.

## Verification

- The regression covering a disjoint cap, an edge crossing, a cap contained inside the polygon, and an empty polygon passes.
- The disjoint-cap assertion failed with the previous half-space algorithm.
- Built `testStelSphereGeometry` and its dependencies in the configured Qt 6.11.2 / GCC 15.3.0 build.
- Full CTest suite: 48/48 passed.

No screenshot is needed for this geometry test.
