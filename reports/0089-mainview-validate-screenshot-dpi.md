# Validate screenshot DPI values

## Defect

The screenshot DPI setting was stored without validation, including when loaded from configuration. Screenshot export converts it to dots per meter with `qRound(dpi * 100 / 2.54)`, whose result is an `int`. Values outside the UI-supported range of 50–6000 could overflow or produce invalid image metadata.

## Change

Clamp the setting to the range exposed by the configuration dialog. Route configuration loading through the setter so loaded and runtime values use the same validation and the effective value is saved and signalled.

## Verification

- Regression cases cover `INT_MIN`, zero, both range boundaries, a valid default, and `INT_MAX`.
- The focused `testScreenshotDpi` executable passes.
- All 60 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed; the defect is in numeric validation and image metadata calculation.
