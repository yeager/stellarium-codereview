# Preserve the fractional TLE epoch

## Finding

`Satellite::calculateEpochFromLine1()` displayed the fractional part of a TLE epoch as a UTC time, but stored `tleEpochJD` as the Julian day of midnight on that date. The satellite age check therefore used an epoch up to almost 24 hours earlier than the TLE specifies. The parser also accepted day numbers outside the selected year and could assign a date in the following year.

## Fix

Parse the TLE year and day-of-year with range checks, apply the standard 1957 year pivot, and retain the fractional day in the Julian date used by the age check.

## Validation

- `testSatellites testTleEpochPrecisionAndValidation` passes under Qt 6.11.2.
- The complete `testSatellites` suite passes (17 tests).
- `Satellites-static` builds successfully.
