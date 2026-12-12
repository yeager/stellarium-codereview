# Serialize server credits correctly

**Severity: Low**

## Finding

`StelSkyImageTile::toQVariantMap()` writes server credit fields into the image credit map. The server credit map remains empty, and server attribution overwrites dataset attribution when both are present. Saving and reloading a tile therefore loses or mislabels its credits.

## Change

Write server credit fields to the server credit map. Add a regression test that serializes dataset and server credits together and checks both maps.

## Verification

- Before the fix, `serverCreditsAreSerializedSeparately` failed because the serialized server short credit was empty.
- Built `stelMain` and `testStelSkyImageTile` with Qt 6.11.2 and GCC 15.3.0.
- All 16 `testStelSkyImageTile` cases passed after the fix.
