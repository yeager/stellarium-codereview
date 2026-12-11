# 0013 — Sort numeric prefixes before suffixes

[Patch](../patches/0013-core-sort-numeric-prefixes-before-suffixes.patch) · Base `fbc3442a02e3bf33df6fccb0284cd010814b2058`

`naturalLessThan()` compares total string lengths after one string's tokens have been exhausted. Leading zeros can make a numeric prefix longer than a name containing a suffix, reversing the expected order: `NGC0001` sorts after `NGC1A`. `A02` and `A2B` are treated as equivalent.

Compare whether either string still has unconsumed characters before applying the existing padding-length tie-breaker. Add ten Qt test rows for padded and ordinary prefixes, numeric order, empty strings, and unchanged padding tie-breaks. Three rows fail before the fix. `ObsListDialog` uses this comparator.

## Files

- [src/core/StelUtils.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/core/StelUtils.cpp)
- [src/tests/testComparisons.cpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComparisons.cpp)
- [src/tests/testComparisons.hpp](https://github.com/Stellarium/stellarium/blob/fbc3442a02e3bf33df6fccb0284cd010814b2058/src/tests/testComparisons.hpp)

## Reproduction and validation

See [test setup](../TESTING.md) for checkout, build and environment commands. Apply preceding patches before testing this patch in isolation.

```bash
"$STELLARIUM_BUILD_DIR/src/testComparisons" testNaturalPrefixes
```

Evidence:

- [before-natural-prefixes.log](../evidence/runtime-tests/before-natural-prefixes.log)
- [after-natural-prefixes.log](../evidence/runtime-tests/after-natural-prefixes.log)

The final series builds and passes all 35 existing test executables; see [CTest output](../evidence/ctest.log). This suite result does not replace the patch-specific checks above.
