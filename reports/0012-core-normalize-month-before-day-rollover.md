# 0012 — Normalize the month before rolling days

[Patch](../patches/0012-core-normalize-month-before-day-rollover.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`changeDateTimeForRollover()` computes day overflow using the month before normalizing it. Months outside 0–13 have a reported length of zero, causing the day loop to advance the month incorrectly. For example, year 2024/month 14/day 1 becomes 2025-03-01 instead of 2025-02-01. Year 2023/month 14/day 30 becomes 2024-03-30 instead of 2024-03-01.

Move the existing month normalization before the day loops. Add seven Qt test rows covering positive/negative months across multiple years, leap-year February, and combined month/day overflow. Five rows fail before the fix. The function is used by `DateTimeDialog`; these tests exercise the utility directly.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testDates.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testDates.cpp)
- [src/tests/testDates.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testDates.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testDates" testMonthRollover
```

Evidence:

- [before-month-rollover.log](../evidence/runtime-tests/before-month-rollover.log)
- [after-date-boundaries.log](../evidence/runtime-tests/after-date-boundaries.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.

## Limits

The test exercises the date utility used by DateTimeDialog, not GUI input events.
