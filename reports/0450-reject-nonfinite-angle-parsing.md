# 0450 — Reject non-finite angle conversions

**Severity: Medium**

`StelUtils::getDecAngle()` accepts digit strings whose conversion to `double` fails or overflows. It ignores the conversion status, then marks the result valid. For example, 400 nines followed by `d` return infinity with `ok == true`. Script coordinate handling can pass that value into view movement.

The parser now checks each populated numeric field and the computed degree and radian values for successful finite conversion. Failed conversions retain the function's invalid-result behavior and leave `ok` false.

## Validation

- Reproduced on Qt 6.11.2: converting 400 nines with `QString::toDouble()` fails and yields a non-finite value; the old angle parser nevertheless set `ok` true.
- Compiled `StelUtils.cpp` and `testConversions.cpp`, updated the `stelMain` archive, and relinked `testConversions`.
- Ran `QT_QPA_PLATFORM=offscreen src/testConversions`: PASS, 83 test cases. The new cases cover oversized degree, hour, minute, and second fields and a large finite angle.
