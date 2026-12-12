# Reject non-finite SIMBAD search positions

**Severity: Low**

## Finding

Recent SIMBAD search entries are read from a JSON settings file. Qt converts the string `"nan"` to a double with a successful conversion flag, so the existing checks admitted non-finite vector components. Selecting that entry passed the vector to `CustomObject`, which normalizes it and creates a persistent sky object with invalid coordinates. SIMBAD lookup results also reach this path without a final finite-value check.

## Fix

Reject non-finite components when loading recent SIMBAD positions, before storing or using a SIMBAD result, and leave the recent-search list unchanged for invalid input.

## Validation

- The Qt regression test covers finite coordinates, `nan`, positive and negative infinity, malformed input, and incorrect list length.
- `testSimbadRecentSearchCoordinates` built and passed all 4 QtTest entries.
- The full `stellarium` build could not validate this patch in the existing `stellarium-bugfix` worktree: that checkout omits the already published atomic recent-search writer from patch 0245, and compilation fails at `StelJsonParser::writeAtomically`.
- The patch was applied after patches 0001–0256 in the series reconstruction.
