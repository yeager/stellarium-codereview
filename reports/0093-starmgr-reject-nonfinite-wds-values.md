# Reject non-finite WDS measurements

## Defect

The WDS double-star parser checked whether position angle and separation converted to floats, but accepted non-finite results. Qt treats `nan` and `inf` strings as successful conversions, so these measurements could be stored and later used by star displays.

## Change

Reject WDS records with non-finite position angles or separations. Existing sentinel values remain unchanged.

## Verification

- The regression reproduced the issue before the fix: `nan` and `inf` values were accepted.
- The focused `testStarCatalogRecords` executable passes (8 test cases).
- All 22,992 bundled WDS rows have finite position angles and separations.
- All 60 CTest tests pass.

No screenshot is needed; the defect is in WDS data parsing.
