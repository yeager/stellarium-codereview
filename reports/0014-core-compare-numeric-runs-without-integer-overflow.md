# 0014 — Compare numeric runs without integer conversion

[Patch](../patches/0014-core-compare-numeric-runs-without-integer-overflow.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`naturalLessThan()` converts digit runs to signed 64-bit integers. Conversion failure is treated as zero: `Star9223372036854775808` sorts before `Star2`, and adjacent numbers above the limit compare as equivalent. Unicode decimal runs such as Arabic-Indic 12 are also converted to zero.

Strip leading zeros, compare significant digit counts, and then compare digit values. Map Unicode decimal values to ASCII for digit-versus-nondigit comparisons, so equivalent numeric tokens have the same ordering relative to letters and punctuation. This avoids numeric overflow and temporary substring allocations.

Add seven numeric comparison rows plus an ordering-contract test covering irreflexivity, asymmetry, transitivity, and transitive equivalence over 14 representative names. Five numeric rows failed before the fix. The ordering test also caught an inconsistent intermediate implementation before final verification.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testComparisons.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComparisons.cpp)
- [src/tests/testComparisons.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComparisons.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testComparisons" testNaturalNumbers testNaturalOrdering
```

Evidence:

- [before-natural-numbers.log](../evidence/runtime-tests/before-natural-numbers.log)
- [after-natural-numbers.log](../evidence/runtime-tests/after-natural-numbers.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
