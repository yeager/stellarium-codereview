# Reject out-of-range declination in spherical regions

## Finding

The spherical-region JSON loader converted RA/Dec values to a vector without checking declination bounds. Declinations such as 91° or -91° were accepted and mapped to positions on the sphere that do not match the supplied coordinates.

## Fix

Reject RA/Dec pairs with non-finite values or declination outside [-90°, 90°]. RA remains unbounded to preserve angular wraparound.

## Validation

Added north and south boundary regressions. They failed before the change. Built and ran both focused cases, together with the non-finite coordinate regression: 4 passed, 0 failed.
