# Serialize sky image tile polygons

**Severity: Medium**

## Finding

`StelSkyImageTile::toQVariantMap()` omitted `worldCoords` and `textureCoords`. The matching loader reads these fields to restore a tile's sky coverage and texture mapping. A serialized polygonal tile therefore reloads without its coverage polygon and can be drawn across the full sky.

## Change

Export each polygon's sky vertices as RA/Dec pairs and include its UV coordinates when the polygons are textured. Add round-trip coverage for textured and untextured tiles.

## Verification

- Before the fix, `polygonDataIsSerialized` failed because the serialized map did not contain `worldCoords`.
- Built `stelMain` and `testStelSkyImageTile` with Qt 6.11.2 and GCC 15.3.0.
- All 17 `testStelSkyImageTile` cases passed after the fix, including reload checks for both polygon types.
