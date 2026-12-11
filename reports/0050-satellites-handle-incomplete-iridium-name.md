# Handle incomplete Iridium TLE names

## Finding

`Satellites::guessGroups()` indexed the second token of any name beginning with `IRIDIUM` without checking that the token existed. A TLE title line containing only `IRIDIUM` is accepted by `parseTleFile()`. When the record is added, group inference called `QStringList::at(1)` on a one-item list, which triggers an assertion or out-of-range access depending on the Qt build.

## Change

Check the token count before reading the number. An incomplete Iridium name is assigned to the general `iridium` and `communications` groups. The group inference helper accepts its supergroup map as an argument so the branch can be unit tested without constructing the GUI module.

## Validation

- `cmake --build /tmp/stellarium-review-build --target testSatellites -j6` — passed.
- `QT_QPA_PLATFORM=offscreen /tmp/stellarium-review-build/plugins/Satellites/src/test/testSatellites` — 13 passed.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build --output-on-failure -j4` — 41/41 passed.

The regression test calls the production group inference function with the incomplete name. No screenshot is relevant to this source-level failure.
