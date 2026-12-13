# Handle empty convex polygon operations

**Severity: High**

## Defect

A default-constructed `SphericalConvexPolygon` is a valid empty region, but several operations assumed that its contour had vertices. `getBoundingSphericalCaps()` accessed `first()` and `last()` unconditionally. A focused test reproduced a SIGSEGV there. Point and cap containment and polygon intersection also reached empty-contour edge checks.

## Fix

Return an empty cap list for an empty polygon; report that it contains no points or caps and intersects no polygon. Preserve empty-subset containment behavior.

## Validation

The new focused test reproduced SIGSEGV before the fix. After the fix, built `stellarium` and `testStelSphereGeometry`; the full geometry test executable passed all 40 tests.
