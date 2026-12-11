# Validate coordinates in Remote Control location updates

## Defect

`POST /api/location/setlocationfields` converted supplied latitude and longitude strings to floats, then passed them to `StelCore::moveObserverTo` without checking geographic ranges or finiteness. Values such as latitude `91`, longitude `181`, or `inf` could become the observer's location. The settings accepted through the location dialog are bounded, but this API path bypassed those controls.

## Change

Validate each coordinate only when its parameter is present. Latitude must be finite and in `[-90, 90]`; longitude must be finite and in `[-180, 180]`. Invalid values return HTTP 400 before the location is moved. Omitted coordinates remain optional, and comma decimal input remains supported.

## Verification

- Built `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testRemoteControl$' --output-on-failure`: passed.
- Added parser cases for valid endpoints, comma decimals, out-of-range values, nonnumeric text, and infinity. These exercise the coordinate parser used by the endpoint; they do not make an end-to-end HTTP request to `LocationService`.

No screenshot is needed for this API validation change.
