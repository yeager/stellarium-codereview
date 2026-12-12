# Validate custom screenshot dimensions

## Finding

The screenshot dialog restricts dimensions to 128–16384 pixels, but configuration loading and the public setters accepted any integer. Invalid persisted or scripted values could reach framebuffer sizing. The debug GPU memory estimate also multiplied dimensions in `int`, overflowing at the supported maximum size.

## Change

Clamp dimensions when loaded and whenever the setters are called. Calculate the debug buffer estimate in `qint64`. Add regression tests for boundary inputs and the maximum-size estimate.

## Verification

- Built `stelMain` and `testScreenshotDimension` with Qt 6.11.2 and GCC 15.3.0.
- `testScreenshotDimension`: 4 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
