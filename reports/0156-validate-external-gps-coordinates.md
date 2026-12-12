# Validate external GPS coordinates

## Finding

`changeLocationFromGPSQuery()` forwarded GPSD, NMEA, and Qt position fixes to the observer without checking latitude and longitude. `StelLocation::isValid()` already rejects non-finite and out-of-range coordinates, but this callback bypassed it. The OS position callback also relied only on `QGeoCoordinate::isValid()`.

## Change

Add a shared geographic-coordinate check and use it in `StelLocation::isValid()`, the GPS callback, and the OS position callback. Invalid GPS fixes are ignored and reported as failed queries before formatting coordinates or moving the observer.

## Validation

Built `stelMain` and `testLocationDistance` with Qt 6.11.2. Tests cover inclusive latitude/longitude boundaries, out-of-range values, NaN, and infinity; all 12 tests passed. `git diff --check` passed.
