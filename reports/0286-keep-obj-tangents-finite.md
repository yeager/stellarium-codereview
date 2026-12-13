# Keep generated OBJ tangents finite

**Severity: Medium**

## Defect

When texture coordinates are absent or degenerate, tangent generation uses the fixed vector `(1, 0, 0)`. For a face whose normal points along the X axis, Gram–Schmidt removes that vector entirely. The code then normalizes zero, producing NaN tangent components.

## Fix

Use a triangle edge for the low-determinant fallback. If accumulated tangents still collapse or become non-finite after orthogonalization, construct a perpendicular fallback from the vertex normal and normalize it with a double-precision length.

## Validation

A regression test using one untextured triangle in the YZ plane failed before the fix because its tangent components were non-finite. It passed afterward. The rebuilt `testStelOBJ` executable passed all 27 tests.
