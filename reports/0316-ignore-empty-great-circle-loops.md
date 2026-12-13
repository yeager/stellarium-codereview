# Ignore empty great-circle loops

**Severity: High**

## Defect

`StelPainter::drawGreatCircleArcs()` permits an empty `StelVertexArray` through its size assertion. For `LineLoop`, it then reads `va.vertex.last()` and `va.vertex.first()`. An empty outline can therefore trigger an invalid access while a spherical region is drawn. `SphericalConvexPolygon::getOutlineVertexArray()` returns a `LineLoop` built directly from its contour, including an empty contour.

## Fix

Return immediately when the vertex array is empty. No great-circle arc can be drawn without vertices.

## Validation

Built the `stellarium` target successfully with Qt 6.11.2 and GCC 15.3.0, using `.build-tmp` for compiler temporary files. No focused runtime test was run because constructing `StelPainter` requires an active OpenGL context.
