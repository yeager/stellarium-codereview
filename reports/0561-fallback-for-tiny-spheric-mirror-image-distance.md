# Fall back for tiny spherical mirror image distances

**Severity: Low**

## Defect

A positive but subnormal `image_distance_div_height` passed the finite-value check. Inverse projection divided by this near-zero zoom factor and returned non-finite vectors.

## Fix

Treat values below `1e-6` as invalid and use the same fallback as other unusable image distances.

## Validation

Built `testSphericMirrorCalculator`. The regression cases passed for a subnormal value and a small positive value (`1e-8`).
