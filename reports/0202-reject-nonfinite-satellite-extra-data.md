# Reject non-finite satellite extra data

**Severity: Low**

## Finding

The satellite extra-data parser accepted `nan` and `inf` for standard magnitude and radar cross-section because `QString::toDouble(&ok)` treats these tokens as successful conversions. The values were then stored and used by magnitude calculations and satellite filters.

## Change

Reject non-finite parsed magnitude and cross-section values. Add regression cases for `nan` and `inf`.

## Verification

- Before the fix, the regression for a `nan` standard magnitude failed because the parser accepted the record.
- Built `Satellites-static` and `testSatellites` with Qt 6.11.2 and GCC 15.3.0.
- All 22 `testSatellites` cases passed after the fix.
