# Handle the optical center in radial undistortion

## Finding

`imagePointToNormalizedCoords()` scaled a distorted position by `ru / rd`. At the optical center, both position and `rd` are zero, so the division produced NaN instead of the center coordinate `(0, 0)`. This can propagate into image directions used by calibration and rotation.

## Fix

Return the center when the input radial position has zero length. Keep nonzero points scaled to the requested undistorted radius.

## Validation

- Built `LensDistortionEstimator-static` and `testRadialPosition` with Qt 6.11.2 and GCC 15.3.0.
- `testRadialPosition`: 4 passed, 0 failed.
- Test cases check the zero-radius center and preservation of direction for a nonzero point.
