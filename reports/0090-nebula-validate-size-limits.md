# Validate DSO size limits

## Defect

The DSO size filter compares each object's angular size against shared minimum and maximum values. The setters accepted inverted, non-finite, and out-of-dialog-range values. An inverted range filters every DSO; non-finite limits can also make the filter reject objects unexpectedly. The dialog exposes 0.01–1200 arcminutes.

## Change

Validate each proposed minimum or maximum together with the other current limit. Reject invalid updates and keep the last valid range. Emit change signals and save settings only after an update is accepted.

## Verification

- Regression tests cover the supported endpoints, reversed ranges, out-of-range values, NaN and infinity.
- The focused `testNebulaCatalogRecords` executable passes (9 test cases).
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.
- All 60 CTest tests pass.

No screenshot is needed; the defect is in the numeric range used by the DSO filter.
