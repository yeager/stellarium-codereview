# Avoid overflow in synchronized time updates

**Severity: Medium**

## Finding

`StelCore::updateTime()` subtracts the stored synchronization timestamp from the current epoch time as `qint64`. RemoteSync accepts a serialized `qint64` timestamp and assigns it to this field. Extreme values can overflow the signed subtraction on every frame, which is undefined behavior and can produce an invalid Julian Day.

A UBSan reproduction using `INT64_MAX - INT64_MIN` reports signed integer overflow.

## Fix

Convert each timestamp to `double` before subtraction. This avoids signed integer overflow and leaves the existing Julian Day range clamp in place.

## Validation

- The UBSan reproduction fails on the original integer subtraction with signed overflow.
- `testTimeRateValidation::calculatesElapsedMillisecondsWithoutSignedOverflow` passes with `qint64` minimum and maximum values and checks an ordinary one-second difference.
- `testTimeRateValidation` and `stellarium` build successfully.
- See [before reproduction](../evidence/runtime-tests/before-time-sync-overflow.txt) and [after validation](../evidence/runtime-tests/after-time-sync-overflow.txt).
