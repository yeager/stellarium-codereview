# Check RA and Dec conversions independently

## Defect

`parseRaDec()` converts right ascension and declination using the same success flag. A non-numeric RA followed by a numeric Dec overwrites the failed status, so malformed coordinates are accepted and converted using zero for RA. This parser is used when loading spherical regions from JSON.

## Change

Convert each coordinate with its own status flag and reject the pair if either conversion fails.

## Verification

- `cmake --build /tmp/stellarium-review-build --target testStelSphereGeometry -j4` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testStelSphereGeometry$' --output-on-failure` passed.
- The regression test loads a spherical region with non-numeric RA and numeric Dec and expects `std::runtime_error`.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
