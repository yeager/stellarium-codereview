# Reject malformed GCVS field values

## Defect

`StarMgr::parseGcvsRecord()` checked the field count and HIP conversion, but converted magnitude, flag, epoch, period and mode fields without checking conversion success or finiteness. It also accepted a blank designation. Malformed rows could therefore create records with default zero values or non-finite numeric data, and an empty designation could enter the variable-star index.

## Change

Reject blank designations, invalid integer fields, invalid numeric fields, and non-finite magnitudes, epochs or periods. Keep blank maximum/minimum magnitude fields supported with the existing `99` sentinel. Parse into a temporary record so a rejected row leaves the caller's outputs unchanged.

## Verification

- The new parser regression failed before the fix because a blank designation was accepted.
- After the fix, `testStarCatalogRecords` passes with invalid text, blank designation, NaN and infinity cases, while the existing empty optional-magnitude case still passes.
- Full CTest suite: 47/47 passed.
- The local GCVS catalog contains 31,315 lines; a field scan found no malformed numeric values. Regression inputs are synthetic malformed rows and do not claim corruption in the bundled catalog.

No screenshot is needed for this data-parser change.
