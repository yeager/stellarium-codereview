# Bound sky culture Mercator latitudes

**Severity: Low**

## Defect

Sky culture map polygons accept geographic latitudes through ±90°, then project them with the EPSG:3857 formula. The projection is singular at the poles. A custom polygon point at latitude 90° maps to about 238 million metres, far beyond the map's cropped extent, distorting the polygon bounds and zoom-to-culture view.

## Fix

Clamp latitude to the finite EPSG:3857 limit before calculating the northing.

## Validation

- `cmake --build stellarium-build-review --target testStelProjector stelMain -j2` — passed.
- `stellarium-build-review/src/testStelProjector testSkyCultureMercatorLatitudeLimits` — 3 passed, 0 failed.
- The regression test checks finite, bounded northings at both poles and zero at the equator.
