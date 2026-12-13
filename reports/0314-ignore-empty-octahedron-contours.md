# Ignore empty octahedron contours

**Severity: Medium**

## Defect

Constructing `OctahedronPolygon` from an empty contour called `splitContourByPlan()`, which accessed the first vertex and caused a segmentation fault. The `SubContour` constructor also accessed the first and last vertex for an empty open contour.

## Fix

Return early for empty open contours and skip empty sub-contours when appending them to a polygon. Empty inputs now produce an empty polygon.

## Validation

Reproduced a SIGSEGV in `testOctahedronPolygon` with an empty vector contour before the fix. After the fix, built `stellarium` and `testStelSphereGeometry`; the focused test passed, including empty vector and open-sub-contour cases.
