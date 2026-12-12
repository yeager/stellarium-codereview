# Validate DSO catalog numeric fields

## Defect

The catalog loader checked record width and sexagesimal component count, then converted numeric fields without checking conversion success or finiteness. Invalid text silently became zero; NaN and infinity could enter object data. Malformed coordinates could be accepted as a valid position.

## Change

Validate required IDs and coordinates, parse all typed numeric columns, reject non-finite numbers, enforce declination bounds, and validate sexagesimal coordinates and component ranges. Blank optional numeric columns remain allowed. Right ascension is not restricted to 360 degrees because the bundled catalog contains finite values above that range.

## Verification

- Regression tests cover invalid integer/float fields, NaN, declination bounds, and malformed or out-of-range sexagesimal coordinates.
- The focused `testNebulaCatalogRecords` executable passes (11 test cases).
- The validator was checked against all 94,899 rows in the bundled default catalog; the existing rows pass the numeric format checks.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.
- All 60 CTest tests pass.

No screenshot is needed; the defect is in catalog parsing.
