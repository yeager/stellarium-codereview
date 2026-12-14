# Keep Mercator pole projection finite

**Severity: Low**

## Defect

The Mercator transform evaluated `log((1 + sin(latitude)) / (1 - sin(latitude)))` at the poles. The CPU method returned `false` for those directions but still left an infinite Y coordinate in its output. The GLSL transform had the same singularity and no validity return value.

## Fix

Clamp the sine input to the nearest representable finite Mercator latitude in both CPU and shader transforms. The CPU method still marks exact poles as outside the projection.

## Validation

Added north- and south-pole assertions to `testStelProjectorMercator`. The focused test passed (3/3).
