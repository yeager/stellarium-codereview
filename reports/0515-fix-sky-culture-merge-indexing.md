# Fix sky culture merge indexing

**Severity: Medium**

## Defect

`mergeLocations()` uses the return value of `updateLocationAfterMerge()` to adjust indices after deleting a polygon. The deletion branch removed the location but returned `false`, so the merge loop skipped shifted entries. When three polygons overlap as a connected group, export could retain two overlapping locations.

## Reproduction

Add three polygons with the same time range: A spans `(0,0)` to `(10,10)`, B spans `(-5,2)` to `(1,8)`, and C spans `(9,2)` to `(15,8)`. A intersects B and C; B and C are disjoint. After merging A with B, the old code leaves C and the merged polygon overlapping. Before the fix, the regression test observed two locations instead of one.

## Fix

Return `true` from the deletion branch so the caller rechecks the index shifted into the deleted slot.

## Validation

- Build `testScmSCLoader` — passed.
- `testScmSCLoader` — passed, including the three-polygon regression case.
- Re-ran the regression test with the old return value — failed (`2` locations remained; expected `1`).
