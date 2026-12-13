# Clamp the Observability angular separation cosine

**Severity: Medium**

## Defect

The Observability plugin computes the angular separation between a target and the Sun with the spherical cosine formula, then passes its result directly to `acos`. For identical coordinates, floating-point rounding can produce a cosine slightly above 1. In a reproduced case at declination `0.16567150846411405` radians, the cosine was `1.0000000000000002`; `acos` returned NaN. This can prevent the plugin from calculating and displaying the best observing night.

## Fix

Use the shared `StelUtils::clampedAcos` helper for the computed cosine. Extend the numerical regression test with the reproduced spherical-coordinate expression.

## Validation

- Regression test `testComputations testClampedAcos`: passed, including the reproduced coordinate expression.
- CTest `testComputations`: passed (1/1).
- `Observability-static` and `testComputations` built successfully with the configured Qt 6.11.2 / GCC 15.3.0 build.
