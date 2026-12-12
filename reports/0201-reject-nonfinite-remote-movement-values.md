# Reject non-finite Remote Control movement values

**Severity: Medium**

## Finding

The `move` and scalar `view` operations used `toDouble(&ok)` and accepted NaN and infinity because Qt reports those tokens as successful conversions. `move` could then store a non-finite pan rate, while `view` passed a non-finite angle into the view-direction calculations.

## Change

Parse supplied `x`, `y`, `az`, and `alt` values with the existing finite-number validator. Reject the request if any supplied value is invalid; preserve partial updates when the other parameter is omitted.

## Verification

- Confirmed with Qt 6.11.2 that `QByteArray::toDouble(&ok)` reports `ok == true` for `nan`, `inf`, and `-inf`.
- Built `RemoteControl-static` and `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0.
- All 55 `testRemoteControl` cases passed, including finite-number rejection checks.
