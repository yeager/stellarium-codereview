# Include all directions in star search bounds

**Severity: Medium**

## Defect

`StarMgr::searchAround()` builds a four-corner spherical bound for the requested field of view, but passed `e2` twice and omitted `e1`. The resulting triangle excluded part of the search area, so stars on that side could be missed before the exact angular-distance filter ran.

## Fix

Build the search polygon with all four distinct corners.

## Validation

A focused geometry test failed with the old repeated-vertex polygon because a point on the omitted side of the requested cone was outside the bound. After the fix, built `stellarium` and `testStarCatalogRecords`; the focused regression test and all nine tests in that executable passed.
