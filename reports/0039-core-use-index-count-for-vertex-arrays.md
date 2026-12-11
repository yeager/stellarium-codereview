# 0039 — Use index counts for indexed vertex arrays

[Patch](../patches/0039-core-use-index-count-for-vertex-arrays.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelVertexArray::specForeachTriangle()` iterated over `vertex.size()` for triangles, triangle fans and triangle strips. For indexed arrays, each iteration reads an element from `indices`; when the index count differs from the vertex count, it can skip primitives or read beyond the index sequence.

Use the number of indices for indexed arrays and the number of vertices for non-indexed arrays. The triangle test also checks that the primitive element count is divisible by three.

## Reproduction and validation

The regression uses three vertices and six valid indices. The old loop bound is the vertex count, so it visits only one triangle from the six-index triangle list. The patched implementation visits the two indexed triangles. Fan and strip cases use six indices as well and verify their four generated triangles.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testStelVertexArray" testIndexedTriangleCounts
```

The full build and all 37 CTest executables pass. All 39 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Files

- `src/core/StelVertexArray.hpp`
- `src/tests/testStelVertexArray.cpp`
- `src/tests/testStelVertexArray.hpp`

## Evidence

- [Baseline regression result](../evidence/runtime-tests/before-indexed-vertex-count.log)
- [Patched regression result](../evidence/runtime-tests/after-indexed-vertex-count.log)
- [Build summary](../evidence/build.log)
- [CTest summary](../evidence/ctest.log)

## Limit

The regression checks primitive visit counts. It does not render these indexed arrays through OpenGL.
