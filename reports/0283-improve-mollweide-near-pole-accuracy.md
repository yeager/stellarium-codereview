# Improve Mollweide accuracy near the poles

**Severity: Medium**

## Defect

The forward projection solves `2θ + sin(2θ) = π sinδ` with five Newton iterations starting from `asin(sinδ)`. Near a pole, the derivative approaches zero and this starting point converges too slowly. A round-trip test using direction `(0.001, 1, 0)` exceeded the angular error limit of `1e-4` radians.

## Fix

For `|sinδ| > 0.9`, initialize from the cubic pole-distance approximation and run Newton iterations in terms of distance from the pole. Keep the existing solver for other latitudes.

## Validation

The new round-trip test failed before the fix and passed afterward. The `testStelProjectorMollweide` case and all 14 tests in `testStelProjector` passed after rebuilding the target.
