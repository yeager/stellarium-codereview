# Fix diameter overlap for full-sky caps

**Severity: Low**

## Defect

`SphericalCap::relativeDiameterOverlap()` returns an incorrect ratio when one cap covers the full sky and the other is on the opposite side of the sphere. The containment check fails for that orientation and the partial-overlap formula returns half the expected value. A 30-degree cap against a full-sky cap returned a value other than the expected diameter ratio of 1/6.

## Fix

Handle full-sky caps before the partial-overlap calculation. Two full-sky caps have a relative diameter overlap of 1; a full-sky cap and another cap use the latter's radius divided by π.

## Validation

The full-sky regression failed before the fix and passed afterward for both argument orders. It also checks two full-sky caps and a zero-radius cap. The full `testStelSphereGeometry` executable passed all 39 tests, and its CTest target passed.
