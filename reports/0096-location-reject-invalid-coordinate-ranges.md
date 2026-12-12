# Reject invalid location coordinate ranges

## Finding

`StelLocationMgr::locationForString` accepts decimal or degree-minute-second coordinates from free-form input. It stores parsed values in a location marked with role `X`. `StelLocation::isValid()` only rejected role `!` and a limited zero-coordinate case, so out-of-range values such as latitude 91 or longitude 181 were considered valid and could be applied as observer coordinates.

## Fix

Make location validity reject non-finite coordinates, latitudes outside [-90, 90], and longitudes outside [-180, 180]. This applies consistently to parsed, loaded, and programmatically created locations.

## Validation

Built and ran `testLocationDistance`: 9 passed, 0 failed. Added regressions for out-of-range and non-finite coordinates.
