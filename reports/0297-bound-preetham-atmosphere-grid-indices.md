# Bound Preetham atmosphere grid indices

**Severity: Medium**

`AtmospherePreetham` stores its grid indices as 16-bit unsigned values. The configured `landscape/atmosphereybin` value had no upper bound, and the aspect-ratio calculation could produce a grid with more than 65,536 vertices. At 1920×1080 with a value of 300, the original calculation produced 139,363 vertices; generated indices wrapped and addressed the wrong vertices, corrupting the atmosphere mesh.

The grid dimensions now retain the requested aspect ratio where possible and stay within the 16-bit index limit. Zero or excessive settings and extreme viewport aspect ratios also produce a nonempty bounded grid.

## Validation

- Reproduced the overflow numerically: 462×300 cells produced 139,363 vertices, exceeding the 65,536-indexable-vertex limit.
- Built `testComputations` and `stellarium`.
- `testAtmosphereGridFitsUnsignedShortIndices`: 3 passed, 0 failed.
- Full `testComputations`: 30 passed, 0 failed.
