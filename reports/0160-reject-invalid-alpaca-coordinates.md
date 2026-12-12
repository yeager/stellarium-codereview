# Reject invalid Alpaca telescope coordinates

## Finding

Alpaca polling converted `RightAscension` and `Declination` values with `QJsonValue::toDouble()` and accepted them without checking the JSON type, finiteness, or coordinate range. A numeric RA of 24 hours or declination of 91 degrees was treated as a successful poll and became the telescope marker position. A non-numeric value could silently convert to zero.

## Fix

Validate both values as JSON numbers, require finite RA in `[0, 24)` hours and declination in `[-90, 90]` degrees, and reject the entire poll when the position is invalid. The same check applies to V4 device-state and V3 property polling. Invalid updates leave the last valid coordinates unchanged and mark the device offline.

## Validation

- Before the fix, `rejectsOutOfRangeDeviceCoordinates` failed against the base source: `onlineChanged.count()` stayed at 1 instead of reaching 2 after RA 24 was returned. The baseline run took 9.16 seconds.
- Built `testTelescopeControl_Alpaca` with Qt 6.11.2 and GCC 15.3.0.
- After the fix, `parsesAlpacaCoordinates` and `rejectsOutOfRangeDeviceCoordinates` passed (4 QtTest cases including setup and cleanup).
- `git diff --check` passed.
