# Reject non-finite imported pixel coordinates

**Severity: Medium**

## Finding

Lens Distortion Estimator imported X and Y pixel positions by checking only `QString::toDouble()` conversion status. Qt reports successful conversion for `nan` and infinities, so those values were inserted into the point list and propagated into image projection and optimization.

## Fix

Parse imported pixel coordinates only when conversion succeeds and the result is finite. Leave the output value unchanged when parsing fails.

## Validation

- A Qt 6.11.2 reproduction confirms `toDouble()` accepts `nan` with `ok=true`; the previous importer therefore accepted it.
- `testLensDistortionCsv` covers finite values, NaN, infinities, malformed text, and unchanged output on failure.
- The test target, LensDistortionEstimator plugin, and full `stellarium` target build successfully.
- See [before reproduction](../evidence/runtime-tests/before-nonfinite-imported-pixels.txt) and [after validation](../evidence/runtime-tests/after-nonfinite-imported-pixels.txt).
