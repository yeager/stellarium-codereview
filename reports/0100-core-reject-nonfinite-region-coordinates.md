# Reject non-finite spherical-region coordinates

## Finding

`SphericalRegionP::loadFromJson` converts RA and declination values with `QVariant::toDouble`. An input component such as the string `inf` converts successfully and was passed to `spheToRect`, producing non-finite region vertices instead of rejecting the malformed region.

## Fix

Require both parsed coordinates to be finite before converting them to a vector.

## Validation

Added a JSON regression with an infinite declination. It failed before the fix. Built and ran `testStelSphereGeometry testLoadingRejectsNonFiniteRaDecComponents`: 3 passed, 0 failed.
