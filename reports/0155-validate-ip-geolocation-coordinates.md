# Validate IP geolocation coordinates

## Finding

`StelLocationMgr::changeLocationFromNetworkLookup()` converted IP geolocation latitude and longitude without checking conversion success, finiteness, or geographic ranges. Invalid text silently became zero, and out-of-range values were passed to `moveObserverTo()`.

## Change

Parse both coordinates together and require finite latitude in [-90, 90] and longitude in [-180, 180]. Invalid results enter the existing lookup failure path and use its fallback location.

## Validation

Built `stelMain` and `testIpGeolocationCoordinates` with Qt 6.11.2. The new tests cover valid boundary values and reject malformed, non-finite, and out-of-range coordinates while preserving output arguments on failure. All 4 test cases passed. `git diff --check` passed.
