# Clamp spherical-cap radii

**Severity: Low**

`SphericalCap::getRadius()` passed `d` directly to `acos`. Stellarium uses `d=2` and `d=-2` as empty and full-sky bounding-cap sentinels, so radius queries on these valid caps returned NaN instead of 0 and π.

Clamp `d` to the cosine domain before calling `acos`.

## Validation

- Regression test failed before the fix: the empty sentinel returned NaN.
- The test checks empty and full-sky sentinel radii.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
