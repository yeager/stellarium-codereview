# Correct the satellite Earth-shadow angle

## Finding

`gSatWrapper::getVisibilityPredict()` used the absolute dot product of Earth-centered satellite and Sun vectors to calculate the Sun–Earth angle at the satellite. Taking the absolute value made the angle identical for satellites on the sunward and anti-sunward sides of Earth. A sunward satellite could therefore be classified as inside Earth's shadow.

## Fix

Calculate the angle between the satellite-to-Earth vector and the satellite-to-Sun vector, and clamp the cosine to its valid range before calling `acos()`.

## Validation

- `testSatellites testEarthSunAngleAtSatellite` verifies zero separation on the anti-sunward side and pi radians on the sunward side.
- The full `testSatellites` suite passes under Qt 6.11.2 (18 tests).
- `Satellites-static` builds successfully.
