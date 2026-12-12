# Skip AngleMeasure endpoints without a valid projection

**Severity: Medium**

## Finding

AngleMeasure ignores the return value of some `unProject()` calls. When projection fails, the corresponding endpoint can remain the zero vector. `calculateEndsOneLine()` divided each endpoint by the other endpoint's norm, producing NaN marker coordinates and a NaN angle. `draw()` could also pass the invalid endpoint to the renderer.

## Change

Return zero marker coordinates and a zero angle when either endpoint is zero or non-finite. Draw a measurement frame only when both of its endpoints are valid.

## Verification

- Before the fix, `testAngleMeasureGeometry` failed because the angle from two zero endpoints was NaN.
- After the fix, `testAngleMeasureGeometry` passed all five QtTest cases, including zero and single-zero endpoints.
- `AngleMeasure-static` built with Qt 6.11.2 and GCC 15.3.0.
