# Reject invalid serialized location coordinates

## Defect

`StelLocation::createFromLine()` converts the serialized latitude and longitude without checking conversion success or bounds. Invalid strings become zero. Since `StelLocation::isValid()` accepts the (0°, 0°) location, a damaged location record can be loaded as a valid location at the Gulf of Guinea. Invalid direction suffixes and out-of-range values are also accepted.

## Change

Require N/S and E/W suffixes, parse finite numeric values, and enforce latitude and longitude ranges before populating the location. Invalid coordinates return the default invalid location.

## Verification

- `cmake --build /tmp/stellarium-review-build --target testLocationDistance -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testLocationDistance$' --output-on-failure` passed.
- Regression cases cover non-numeric coordinates, missing suffixes, non-finite latitude and values outside the geographic ranges.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
