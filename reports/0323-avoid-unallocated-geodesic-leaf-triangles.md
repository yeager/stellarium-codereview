# Avoid unallocated geodesic leaf triangles

**Severity: Medium**

## Defect

`StelGeodesicGrid::visitTriangles()` formed a pointer to a child triangle before checking whether the current triangle was at the requested leaf level. The leaf table is not allocated. In a debug build, visiting level 0 dereferenced a null table and crashed with SIGSEGV.

## Fix

Access the triangle table only when another subdivision level will be visited.

## Validation

Added a traversal test for levels 0 and 1, expecting 20 and 100 total visited triangles. The pre-fix debug test reproduced SIGSEGV at address 0. After the fix, the debug test and all 14 tests in `testStarCatalogRecords` passed. The release builds of `stellarium` and `testStarCatalogRecords` also succeeded.
