# Bound conjunction search results

## Finding

`scanConjOpp()` samples half a step before the requested start to detect nearby minima. It inserted every refined minimum without checking its date against the requested interval. A conjunction just before `findNext()`'s start could therefore be returned as the next event; the symmetric boundary could affect `findPrev()`.

## Change

Check each refined event date against the scan interval before inserting it. Add tests for events before, at and after interval boundaries.

## Verification

- Built `TimeNavigator-static`, `stelMain` and `testTimeNavigatorExtremum` with Qt 6.11.2 and GCC 15.3.0.
- `testTimeNavigatorExtremum`: 7 QtTest cases passed, including setup and cleanup.
- `git diff --check` passed.
