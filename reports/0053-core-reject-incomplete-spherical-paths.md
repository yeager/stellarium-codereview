# Reject incomplete spherical PATH contours

## Finding

The spherical-region JSON loader indexed the starting coordinate of a `PATH` contour without checking that it was present. It also indexed arguments for `greatCircleTo` and `smallCircle` commands without validating their lengths. Truncated path data could therefore access elements outside the supplied lists.

## Change

Validate the starting coordinate and command argument counts before indexing. Reject paths that contain fewer than three vertices with `std::runtime_error`, matching the loader's existing malformed-input behavior.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testStelSphereGeometry -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testStelSphereGeometry` — 20 passed, including incomplete and complete PATH cases.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 42/42 passed.

No screenshot applies to this JSON parser failure.
