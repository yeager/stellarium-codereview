# Reject non-finite sky-image tile data

## Finding

The sky-image tile loader accepted `minResolution="nan"` because conversion success was treated as sufficient. Tile selection sorts by minimum resolution, so a NaN key does not have normal floating-point ordering. The same loader also accepted non-finite luminance, sky coordinates, and texture coordinates.

## Fix

Reject non-finite metadata and coordinate components before conversion or insertion into tile geometry. Sky declination is also constrained to [-90°, 90°]. Non-finite brightness conversion results are rejected.

## Validation

The new `minResolution="nan"` regression failed before the fix. Added cases for NaN and infinities in resolution, luminance, sky coordinates, and texture coordinates. Built and ran `testStelSkyImageTile`: 14 passed, 0 failed.
