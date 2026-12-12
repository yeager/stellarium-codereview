# Validate sky-image tile birth dates

## Finding

The tile loader converted `birthJD` without checking conversion success or finiteness. Invalid text became zero, and NaN comparisons are false. In either case the draw-time date gate could silently show a tile before its intended date.

## Fix

When `birthJD` is present, require a valid finite Julian date before storing it. The existing default remains for descriptors without this optional field.

## Validation

Added cases for `nan`, `inf`, and malformed text. The regression failed before the fix. Built and ran `testStelSkyImageTile`: 15 passed, 0 failed.
