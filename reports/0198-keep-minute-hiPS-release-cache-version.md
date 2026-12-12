# Preserve HiPS release time in cache versions

**Severity: Medium**

## Finding

HiPS remote URLs used the integer Julian day as their cache version. A survey update later on the same day therefore kept the same tile URLs and could continue showing cached tiles. HiPS release dates include minute precision, so the cache key should preserve the fractional day.

## Change

Format the release date to eight decimal places for the URL version parameter. Add a regression test showing that release times one minute apart on the same day produce different cache versions.

## Verification

- Before the fix, the regression test failed because both times produced the same version.
- Built `stelMain` and `testHipsPropertyLine` with Qt 6.11.2 and GCC 15.3.0.
- All six `testHipsPropertyLine` cases passed after the fix.
