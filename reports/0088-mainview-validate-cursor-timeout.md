# Validate cursor-timeout values

## Defect

`setCursorTimeout()` multiplied caller input by 1000 and cast it to an integer without validation. Non-finite or excessively large values can exceed the integer range; negative values produce an invalid timer interval. The configuration control accepts values from 0 to 3600 seconds.

## Change

Clamp finite values to the configuration range, retain the current value for NaN or infinity, and save and signal the effective timeout.

## Verification

- Regression tests cover negative, zero, in-range, over-range, NaN, and infinite values.
- The focused `testCursorTimeout` executable passes.
- All 59 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this timer setting.
