# Reject invalid spherical-cap apertures

## Finding

The spherical-region loader converted a cap aperture directly with cosine without validating its domain. Values such as 181° and -1° were accepted and turned into cap radii unrelated to a valid aperture.

## Fix

Require cap apertures to be finite and within [0°, 180°] before converting them to the cosine representation.

## Validation

Added regressions for -1° and 181° and a boundary case at 180°. The invalid cases failed before the fix. The complete `testStelSphereGeometry` suite passes: 28 passed, 0 failed.
