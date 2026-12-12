# Handle a zero quadratic distortion term

## Finding

For the Poly5 radial distortion model, the derivative is `1 + 3*k1*r² + 5*k2*r⁴`. When `k2` is zero and `k1` is nonnegative, the derivative has no positive root, so the model has no finite undistorted-radius limit. The existing calculation divided by `10*k2` and returned NaN. The renderer uses this limit to decide which pixels to discard.

## Fix

Handle `k2 == 0` directly: return the unlimited radius when `k1 >= 0`, and retain the finite root for `k1 < 0`. Keep the calculation in a helper that can be tested independently.

## Validation

- Built `LensDistortionEstimator-static` with Qt 6.11.2 and GCC 15.3.0.
- Built and ran `testPoly5DistortionLimit`: 5 passed, 0 failed.
- Test cases cover zero coefficients, positive `k1`, and negative `k1` with zero `k2`.
