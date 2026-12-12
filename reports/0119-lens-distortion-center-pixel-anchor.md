# Center the image rotation anchor on a pixel

## Finding

`screenPointToImagePoint()` maps the optical center to pixel coordinates `((width - 1) / 2, (height - 1) / 2)`. The default image rotation anchor used `(width / 2, height / 2)`, placing it half a pixel to the right and down for both even and odd image dimensions.

## Fix

Initialize the rotation anchor using the image pixel-coordinate center.

## Validation

- Built `LensDistortionEstimator-static` and `testImagePixelCoordinates` with Qt 6.11.2 and GCC 15.3.0.
- `testImagePixelCoordinates`: 3 passed, 0 failed.
- Test cases cover even and odd image dimensions.
