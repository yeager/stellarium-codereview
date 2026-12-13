# Validate NexStar position frames

**Severity: Medium**

The NexStar RA/Dec parser converted every response byte to a hexadecimal nibble without checking its range. Invalid characters could overflow signed `int` accumulators and be published as telescope coordinates.

Validate all 16 nibbles and delimiters before updating either coordinate. Accumulate into unsigned 32-bit values to avoid signed-shift overflow for valid frames with the high bit set.

## Validation

- `testNexStarResponse`: 4 passed, 0 failed. Tests cover valid boundary values, invalid hex characters, delimiters, and short frames.
- `TelescopeControl_NexStar` and the test target built successfully.
- `git diff --check`: passed.
