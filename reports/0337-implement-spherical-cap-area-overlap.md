# Implement spherical cap area overlap

**Severity: Medium**

## Defect

`SphericalCap::relativeAreaOverlap()` contained an unconditional assertion, so any caller aborted in debug builds. The API had no usable implementation for cap overlap.

## Fix

Compute overlap using the intersection of polygonized cap boundaries. Handle full-sky caps and zero-area point caps before area division.

## Validation

Added coverage for identical and distinct points, point-versus-cap, nested caps, disjoint hemispheres, perpendicular hemispheres, and full-sky overlap. Built `stelMain` and `testStelSphereGeometry`. The focused overlap test passed (3 QtTest entries). The full geometry executable passed 23 tests, then stopped at the separate `testUnknownRegionOperatorsAreRejected` assertion in JSON type validation.
