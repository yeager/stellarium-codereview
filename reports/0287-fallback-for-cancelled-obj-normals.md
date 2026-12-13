# Handle cancelled generated OBJ normals

**Severity: Medium**

## Defect

When generated face normals cancel at a shared vertex, such as two identical faces with opposite winding, the accumulated normal is zero. Normalization then produces NaN components, which also contaminates generated tangents.

## Fix

Remember the first finite nonzero face normal for each vertex. Use it when the accumulated normal is zero or non-finite, and normalize using a double-precision length. Use a fixed finite normal only when no usable face normal exists.

## Validation

The regression test with two oppositely wound faces failed before the fix because the generated normals were non-finite. It passed afterward and verifies the fallback direction. The rebuilt `testStelOBJ` executable passed all 28 tests.
