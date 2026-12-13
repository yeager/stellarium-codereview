# Preserve spherical-region enlargement sentinels

**Severity: Medium**

`SphericalRegion::getEnlarged()` applied `acos()` to the bounding-cap sentinel values used by empty and full-sky regions. These values are outside the cosine domain, so enlargement returned a cap with a NaN radius for margins below π. Enlarging an empty region by π also incorrectly returned the full sky.

Keep empty regions empty and return full-sky regions when the bounding cap already represents all sky before performing the radius calculation.

## Validation

- Regression test failed before the fix for an empty region with margin `0`.
- Regression tests cover empty and full-sky regions with margins `0`, `0.1`, and π.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
