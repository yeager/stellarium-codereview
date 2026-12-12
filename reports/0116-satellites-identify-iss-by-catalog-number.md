# Identify the ISS by catalog number

## Finding

`Satellite` assigned `isISS` from `name.compare("25544")`. `QString::compare()` returns zero for equal strings and nonzero for different strings, so the condition marked nearly every satellite as the ISS and left the ISS itself unmarked. The built-in catalog identifies the ISS by catalog number `25544` and display name `ISS (ZARYA)`.

## Fix

Compare the satellite catalog ID with `25544` and use the same helper for a focused regression test.

## Validation

- Built `Satellites-static` and `testSatellites` with Qt 6.11.2 and GCC 15.3.0.
- `testSatellites testInternationalSpaceStationIdentification`: 3 passed, 0 failed.
- The regression checks catalog number `25544`, a different catalog number, and the display name.
