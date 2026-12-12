# Reject undersized lens-calibration images

**Severity: Medium**

## Finding

Lens calibration normalized pixel coordinates by `min(width - 1, height - 1)`. A one-pixel image dimension makes the denominator zero. Such images were accepted, leaving coordinate conversion and Lensfun model generation with non-finite values.

## Fix

Reject images smaller than 2 pixels in either dimension, clear the active image, disable image-dependent actions, and show a warning before image calculations run.

## Validation

Added dimension-boundary tests for 1×1, 1×N, N×1, and 2×2 images. Built `LensDistortionEstimator-static` and `testLensImageSize`; all three QtTest cases and the focused CTest passed.
