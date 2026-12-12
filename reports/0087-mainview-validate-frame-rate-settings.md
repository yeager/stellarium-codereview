# Validate frame-rate settings

## Defect

The public minimum and maximum FPS setters accepted zero, negative, and non-finite values. A zero minimum reached the frame-timer calculation as `1000 / 0`; a positive minimum below one FPS could also produce an interval outside the supported rate shown in the configuration UI. The setters saved the requested value even when their min/max relationship changed the effective value.

## Change

Keep the current rate when the request is non-finite or non-positive, clamp positive rates below 1 FPS to 1, maintain the min/max ordering, and save the effective rate.

## Verification

- Regression tests cover zero, negative, NaN, infinity, sub-1 FPS values, and min/max ordering.
- The focused `testFrameRateSettings` executable passes.
- All 58 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for these numeric settings.
