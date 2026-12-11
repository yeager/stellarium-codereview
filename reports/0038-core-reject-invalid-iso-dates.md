# 0038 — Reject invalid ISO date and time fields

[Patch](../patches/0038-core-reject-invalid-iso-dates.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`StelUtils::getDateTimeFromISO8601String()` checked syntax and numeric conversion but did not check field ranges. It accepted dates such as `2024-02-30T12:00:00` and passed them to `getJDFromDate()`, which normalized invalid dates through its fallback calculation. Invalid clock fields were accepted as well. This parser is used by script date handling and local-time conversion.

Check month and day against Stellarium's Julian/Gregorian month-length function, exclude the missing dates 1582-10-05 through 1582-10-14, and require valid hour, minute and second ranges. The separate `getJDFromDate()` rollover behavior is unchanged.

## Reproduction and validation

The new `TestDates::testInvalidISO8601Fields` fails on the unpatched parser: `2024-02-30T12:00:00` returns `ok=true`. With this patch, it rejects seven invalid date/time strings. It also accepts a Gregorian leap day, a Julian leap day, and the dates on either side of the 1582 calendar gap.

```bash
QT_QPA_PLATFORM=offscreen "$STELLARIUM_BUILD_DIR/src/testDates" testInvalidISO8601Fields
```

The full build and all 37 CTest executables pass. All 38 patches apply in order to the recorded base and reproduce the affected working-tree files.

## Files

- `src/core/StelUtils.cpp`
- `src/tests/testDates.cpp`
- `src/tests/testDates.hpp`

## Evidence

- [Before: regression fails](../evidence/runtime-tests/before-invalid-iso-date.log)
- [After: regression passes](../evidence/runtime-tests/after-invalid-iso-date.log)
- [Build summary](../evidence/build.log)
- [CTest summary](../evidence/ctest.log)

## Limit

The regression covers representative invalid fields and calendar boundaries. It does not test every supported historical year.
