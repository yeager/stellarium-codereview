# Return zero area for an empty convex polygon

## Finding

`SphericalConvexPolygon` provides a default empty state and reports it through `isEmpty()`, but `getArea()` unconditionally accessed the first contour vertex. Calling the area method on an empty polygon therefore indexed an empty vector.

## Change

Return zero before accessing the contour when it is empty.

## Validation

Built `testStelSphereGeometry` with Qt 6.11.2. The targeted test passed and confirms an empty polygon reports zero area.
