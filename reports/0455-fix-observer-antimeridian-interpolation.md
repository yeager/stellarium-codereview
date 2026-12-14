# Interpolate observer longitude across the antimeridian

**Severity: Medium**

`SpaceShipObserver::update()` linearly interpolates longitude values. Moving between nearby locations at +179° and −179° therefore travels through 0° and takes the long route across the planet.

Longitude interpolation now uses the shortest signed angular difference and wraps intermediate results into the conventional range.

## Validation

- Compiled `StelObserver.cpp` as part of the application build.
- Compiled and ran `testLongitudeInterpolation` manually with Qt 6.11.2: PASS, 4 QtTest cases for both antimeridian directions and ordinary interpolation.
- The complete application build stopped in unrelated `SearchDialog.cpp`: it calls `StelJsonParser::writeAtomically`, which is absent from the current source checkout.
