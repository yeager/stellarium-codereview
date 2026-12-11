# Validate the default satellite hint color

## Defect

`Satellites::setDataMap()` converts a catalog's top-level `hintColor` to a list and immediately reads indices 0, 1 and 2. A non-list value or a list with fewer than three elements reaches an out-of-range access while loading the satellite catalog. Non-numeric components are also silently converted to zero.

## Change

Parse all three color components before updating the default. If the value has the wrong shape or any component cannot be converted, retain the current default color and list.

## Verification

- `testParseHintColor` covers empty, short, non-numeric and valid values. Failed parses leave the output color unchanged.
- `cmake --build /tmp/stellarium-review-build --target testSatellites -j4` passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/plugins/Satellites/src/test/testSatellites testParseHintColor` passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` passed all 45 test executables.
