# Handle short triangle fans

**Severity: Medium**

## Defect

`StelVertexArray::foreachTriangle()` read the first element of a triangle fan before checking its size. An empty fan triggered a Qt bounds assertion and aborted the process. Fans with one or two vertices also contain no triangles and should produce no callbacks.

## Fix

Check the element count before accessing the first vertex, texture coordinate, color, or index. Return without visiting triangles when fewer than three elements are present.

## Validation

Added `testShortTriangleFans` for fans with zero, one, and two vertices. Before the fix, the zero-vertex case aborted at `QList::at(0)` with SIGABRT. After the fix, the focused test and all 8 tests in `testStelVertexArray` passed in the debug build.
