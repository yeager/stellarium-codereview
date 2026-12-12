# Handle zero-constant quadratic roots

## Finding

The lens-distortion plugin's quadratic solver evaluated `2*c/u` when `a` was nonzero and both `b` and `c` were zero. In that case `u` is zero, producing a NaN root. The PTLens cubic solver can reach this case when it factors a polynomial with a repeated zero root, then sorts the resulting roots.

## Fix

Handle linear equations and zero-constant quadratics before using the stable quadratic formula. Move the solver into a small header so its edge cases can be tested without initializing the plugin UI.

## Validation

- Built `LensDistortionEstimator-static` with Qt 6.11.2 and GCC 15.3.0.
- Built and ran `testQuadraticRoots`: 4 passed, 0 failed.
- Regression cases check finite roots for `2x² = 0` and the root of `2x - 4 = 0`.
