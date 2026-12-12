# Bound power-of-two rounding at integer overflow

Severity: Low

`getBiggerPowerOfTwo()` repeatedly left-shifted a signed `int`. For inputs above `2^30`, the next shift overflows to a negative value, after which the loop condition remains true and the loop does not terminate. This helper is used when allocating text textures and by texture-size handling.

The function now uses unsigned arithmetic for the rounding loop and returns zero when the next power of two cannot be represented as a positive `int`. Regression checks cover `2^30`, the first value above it, and `INT_MAX`.

Validation: `stelMain` and `testComputations` built with Qt 6.11.2 / GCC 15.3.0. `testComputations testGetBiggerPowerOfTwo` passed all 3 QtTest entries.
