# Fall back for invalid spherical mirror image distance

**Severity: Low**

## Defect

The spherical mirror projector accepted zero, negative, NaN, and infinite `image_distance_div_height` settings. The value becomes horizontal and vertical zoom factors; inverse projection divides by them, producing invalid coordinates.

## Fix

Use the legacy scaling-based fallback when the setting is invalid, and fall back to a safe scaling factor if that legacy setting is invalid as well.

## Validation

Built `testSphericMirrorCalculator`. Its new cases passed for zero, negative, NaN, and both infinities.
