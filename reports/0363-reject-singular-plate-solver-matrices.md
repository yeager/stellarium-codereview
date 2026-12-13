# Reject singular plate-solver matrices

**Severity: Medium**

`PlateSolver::parseWcsText()` accepted a CD matrix if any one coefficient was nonzero. A singular matrix could therefore mark a WCS solution valid even though the pixel-to-sky transform collapses an image dimension. The Nebula Textures dialog then used the invalid solution for image corner coordinates.

Reject matrices whose determinant is zero or numerically indistinguishable from zero after scaling coefficients by their largest magnitude. The scaled determinant avoids overflow and makes the check independent of pixel scale.

## Validation

- Before the fix, `rejectsSingularCdMatrix` failed: a complete WCS with proportional CD rows was accepted.
- After the fix, `testPlateSolver`: 8 passed, 0 failed.
- `git diff --check`: passed.
