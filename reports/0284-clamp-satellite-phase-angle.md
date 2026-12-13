# Clamp the satellite phase-angle cosine

**Severity: Medium**

## Defect

Satellite phase angle calculation passed a spherical cosine directly to `acos`. Floating-point rounding can move the cosine outside `[-1, 1]`; for a valid identical direction with declination `-0.31133294606743855`, the computed cosine is `1.0000000000000002`, producing NaN.

## Fix

Calculate the cosine from the direction vectors and clamp it to `[-1, 1]` before calling `acos`.

## Validation

The regression test failed before the clamp with a NaN result and passed afterward. The rebuilt `testSatellites` executable passed all 26 tests.
