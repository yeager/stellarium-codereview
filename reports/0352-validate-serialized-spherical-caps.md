# Validate serialized spherical caps

**Severity: Medium**

The spherical-cap stream reader passed serialized values directly to `SphericalCap`. A non-finite aperture remained accepted, a non-unit normal triggered the constructor assertion when the aperture was nonzero, and a truncated record could reach the constructor with an uninitialized aperture value.

Check stream status, require finite components and aperture, and apply the constructor's normal-vector requirement before constructing the cap. Invalid records set `ReadCorruptData` and return a null region. Finite aperture values are not range-limited because the geometry uses values outside [-1, 1] for sentinel caps.

## Validation

- Regression test failed before the fix: a NaN aperture left the stream status `Ok`.
- Tests cover non-finite aperture, non-unit and non-finite normal, and a truncated record.
- `testStelSphereGeometry`: passed.
- `git diff --check`: passed.
