# Reject collinear Sky Culture Maker artwork anchors

**Severity: Medium**

Sky Culture Maker builds a projective transform by inverting a matrix formed from three artwork anchor pixels. When the anchors become collinear, the matrix is singular. `Matrix4::inverse()` returns a default matrix for a singular input, after which the artwork mesh and its bounds are computed from invalid values.

`setupArt()` now rejects a zero-area anchor triangle before the inverse and clears the setup state so stale geometry is not drawn. The check uses a 64-bit cross product. Regression coverage accepts non-collinear points and rejects horizontal, vertical, diagonal, and repeated anchors.

Validation: built `SkyCultureMaker-static` and `testScmArtworkAnchorGeometry` with Qt 6. CTest passed (1/1).
