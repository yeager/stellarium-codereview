# Reject non-finite manual-import colors

**Severity: Low**

The Solar System Editor color parser accepted `nan` because its range comparisons are false for NaN. It then passed the value to `QColor`, which rejected that channel while the parser continued and assigned a partially updated color.

Parse all RGB and optional alpha channels into a temporary color, rejecting non-finite or out-of-range values before changing the current color.

## Validation

- Regression test failed when the finite-value check was removed: `nan, 0.5, 0.6` was accepted.
- Tests cover NaN and infinities in RGB and alpha, preservation of the prior color, and valid RGB/RGBA input.
- `testSolarSystemEditor`: passed with the fix.
- `git diff --check`: passed.
