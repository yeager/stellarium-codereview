# Validate spherical region operator arguments

## Finding

The spherical-region JSON loader relied on `Q_ASSERT` for `INTERSECTION` and `SUBTRACTION` argument counts, then indexed the lists. In release builds those assertions are disabled. The `CONVEX_POLYGON` branch indexed its contour without checking that it was supplied. Malformed geometry could therefore access missing list elements.

## Change

Check the required list sizes and throw `std::runtime_error` before indexing. The checks run in release builds and use the loader's existing invalid-input error mechanism.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testStelSphereGeometry -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/src/testStelSphereGeometry` — 21 passed, including missing-argument cases.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 42/42 passed.

No screenshot applies to these JSON parser cases.
