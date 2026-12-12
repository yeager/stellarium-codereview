# Bound TOAST survey grid levels

## Finding

The TOAST survey level is read from configuration and passed directly to `ToastGrid`. The grid constructor evaluates `1 << level` and uses the result to size a square vector. An out-of-range setting can trigger an invalid shift, integer overflow or an impractically large allocation. The grid setup also assumes a minimum level of one.

## Change

Clamp the configured survey level in both `ToastSurvey` and `ToastGrid` to 1–11. The upper bound matches the application's default level; it keeps the full grid allocation within the size used by the current default configuration. Add regression coverage for negative, zero, in-range and extreme values.

## Verification

- Reproduced the previous shift under UndefinedBehaviorSanitizer: `1 << INT_MAX` reports an oversized shift exponent.
- Built `stelMain` and `testToastMaxLevel` with Qt 6.11.2 and GCC 15.3.0.
- `testToastMaxLevel`: 3 QtTest cases passed (including setup and cleanup).
- `git diff --check` passed.
