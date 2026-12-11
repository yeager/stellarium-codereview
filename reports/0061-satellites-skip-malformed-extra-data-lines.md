# Skip malformed satellite extra-data lines

## Defect

`loadExtraData()` reads tab-separated records from the embedded `satellites.dat` resource and indexes fields 0, 1 and 2 without checking the field count. A truncated or malformed non-comment line can trigger an out-of-range assertion while the Satellites plugin initializes. Invalid numeric fields also silently become zero.

## Change

Parse each record with checked field counts and numeric conversions. Skip invalid records, while retaining records whose magnitude or radar cross-section field is empty. The loader uses the same parser covered by the regression test.

## Verification

- `cmake --build /tmp/stellarium-review-build --target testSatellites -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testSatellites$' --output-on-failure` passed.
- The test covers short records, invalid identifiers and values, valid values, and empty optional values.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
