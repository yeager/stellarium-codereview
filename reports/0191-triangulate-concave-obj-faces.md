# Triangulate concave OBJ faces

**Severity: Medium**

## Finding

`StelOBJ::parseFace()` triangulated every polygon as a fan from its first vertex. For concave polygons, this can create triangles outside the polygon or with reversed winding. Rendered OBJ scenery can therefore contain incorrect filled areas or lose triangles under face culling.

## Change

Project non-triangular faces onto their dominant plane and triangulate them by clipping ears while preserving input winding. Reject degenerate or non-simple polygons that cannot be triangulated by this method. Triangles keep the existing direct path.

## Verification

- Before the change, the regression test for an eight-vertex concave U-shaped face failed because fan triangles had reversed winding.
- Built `stelMain` and `testStelOBJ` with Qt 6.11.2 and GCC 15.3.0.
- All 19 `testStelOBJ` cases passed. The new test checks both polygon windings, triangle winding, and total projected area.
