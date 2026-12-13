# Reject degenerate OBJ triangles

**Severity: Medium**

## Defect

OBJ triangles bypass the degeneracy check used for faces with more than three vertices. A collinear triangle or a face with repeated positions is accepted. When normals are generated, its zero-area normal is normalized, producing non-finite vertex normals.

## Fix

Reject three-vertex faces whose position cross product is zero before adding their indices.

## Validation

The regression tests for collinear positions and repeated positions failed before the fix because both files loaded successfully. Both tests passed after the fix. The rebuilt `testStelOBJ` executable passed all 26 tests.
