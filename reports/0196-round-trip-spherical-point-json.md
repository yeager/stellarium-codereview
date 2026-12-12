# Round-trip spherical point JSON

**Severity: Medium**

## Finding

`SphericalPoint::toQVariant()` emits the `POINT` operator, but the region loader did not recognize it. The coordinate pair was also flattened into separate list elements. JSON emitted for a spherical point therefore could not be loaded back.

## Change

Keep the coordinate pair nested and add a `POINT` loader branch that validates the operator shape and parses the finite RA/Dec pair.

## Verification

- Before the fix, `testSphericalPointVariantRoundTrip` failed with `unsupported operator "POINT"`.
- Built `stelMain` and `testStelSphereGeometry` with Qt 6.11.2 and GCC 15.3.0.
- All 35 `testStelSphereGeometry` cases passed after the fix, including the point direction round trip.
