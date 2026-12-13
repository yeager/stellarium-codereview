# Write persistent JSON atomically

**Severity: Medium**

## Defect

Several persistent JSON files were opened with truncation before serialization. If a write or flush failed, the previous complete file had already been destroyed, leaving settings, stored telescope points, custom objects, star catalog selections, or bookmarks incomplete or unreadable.

## Fix

Write these JSON files through `StelJsonParser::writeAtomically`, which commits the replacement only after the complete serialized document is written. Updated paths include custom objects, star catalog settings, telescope configurations and points, MPC bookmarks, and AstroCalc bookmarks.

## Validation

Built `stellarium`, including the affected core and plugin targets. The `testStelJsonParser` executable passed all 8 tests, including the atomic writer test.
