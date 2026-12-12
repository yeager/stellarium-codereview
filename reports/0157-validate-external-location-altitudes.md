# Validate external location altitudes

## Finding

GPSD, NMEA, and Qt position callbacks converted external altitude values to `int` without checking finiteness or range. Infinite and out-of-range values could reach floating-point-to-integer conversions, which are undefined when the value is not representable.

## Change

Check altitude values against the finite `int` range before conversion in each GPS and OS position callback. Preserve the existing behavior for absent 2D altitude and NaN altitude by using zero; reject other invalid values.

## Validation

Built `stelMain` and `testLocationDistance` with Qt 6.11.2. Tests cover both `int` boundaries, NaN, infinity, and values beyond each boundary. All 13 tests passed. `git diff --check` passed.
