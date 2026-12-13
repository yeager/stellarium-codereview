# Reject invalid serialized spherical points

**Severity: Medium**

The spherical-region stream reader passed point coordinates directly to `SphericalPoint`. That constructor asserts that the vector is normalized. A zero, non-finite, or otherwise non-unit vector in a serialized record therefore aborts Debug builds; builds without assertions retain an invalid point.

Check the stream status and vector norm before constructing the point. Invalid records set `ReadCorruptData` and return a null region.

## Validation

- Regression test reproduced the failure: a zero vector triggered the constructor assertion and terminated the test process.
- Regression cases for zero, non-finite, and non-unit vectors pass after the fix and return `ReadCorruptData`.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
