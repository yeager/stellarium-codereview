# Reject antipodal endpoints in great-circle intersections

**Severity: Medium**

## Defect

The great-circle intersection helpers normalize cross products of endpoint pairs. Exactly antipodal endpoints have a zero cross product and do not define a unique great circle. The helpers previously marked the result successful after normalizing that zero vector, allowing a non-finite intersection to propagate into geometry operations. A regression test reproduced the false success result.

## Fix

Reject an endpoint pair when its computed cross product is exactly zero and return `ok == false`. Keep the existing near-coincident check. Avoid a broad near-antipodal dot-product threshold: octahedron clipping uses extremely small directional offsets to disambiguate some edges, and those must continue to work.

## Validation

The antipodal regression failed before the fix and passed afterward for both overloads. The full `testStelSphereGeometry` executable passed all 39 tests, including the spherical-cap overlap regression that exercises clipped hemisphere contours. The CTest target passed.
