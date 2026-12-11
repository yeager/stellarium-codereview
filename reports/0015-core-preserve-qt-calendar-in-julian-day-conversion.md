# 0015 — Preserve Qt's calendar when converting Julian days

[Patch](../patches/0015-core-preserve-qt-calendar-in-julian-day-conversion.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`qDateTimeToJd()` uses Qt's proleptic Gregorian calendar, but `jdToQDateTime()` reconstructs year/month/day using Stellarium's historical Julian/Gregorian switch. Consequently, a Qt date of 1500-01-01 returns as 1499-12-23. Year 1 BCE can return an invalid `QDateTime` because Qt has no year zero.

Construct the date with `QDate::fromJulianDay()` and retain the existing time extraction and day-wrap handling. Add six UTC round-trip rows spanning modern dates, the Gregorian reform, and BCE years. Four rows failed before the fix. This patch changes the Qt adapter; it does not change Stellarium's historical-calendar date conversion functions.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testConversions.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.cpp)
- [src/tests/testConversions.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testConversions.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testConversions" testQtDateTimeRoundTrip
```

Evidence:

- [before-qt-datetime-roundtrip.log](../evidence/runtime-tests/before-qt-datetime-roundtrip.log)
- [after-qt-datetime-roundtrip.log](../evidence/runtime-tests/after-qt-datetime-roundtrip.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

UTC conversion is tested. Local timezone transitions are outside this regression test.
