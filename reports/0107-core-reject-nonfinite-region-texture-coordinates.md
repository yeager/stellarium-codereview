# Reject non-finite spherical-region texture coordinates

## Finding

The map-based textured-region loader checked texture-coordinate conversion status but accepted NaN and infinity. Those values were stored in textured polygon vertices and could reach rendering.

## Fix

Require both texture-coordinate components to be finite before storing them.

## Validation

Added NaN and infinity JSON cases. The new regression failed before the fix. The complete `testStelSphereGeometry` suite passes: 30 passed, 0 failed.
