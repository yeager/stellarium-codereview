# Avoid stale references during solar-eclipse refinement

**Severity: High**

`computeNSLimitsOfShadow()` reserves `solutionsPerTime` for its initial samples, then inserts refined samples into that vector. The zeta refinement loop keeps an outer reference to `solutionsPerTime[i-1]` and uses `solA.values.size()` as the inner loop condition. When an insertion reallocates the vector, that reference is invalidated and the next loop condition reads freed storage.

The refinement iterator now snapshots the sample count before running callbacks. The callback reloads solution references by index after each insertion.

A small AddressSanitizer reproduction using the same full-capacity vector insertion pattern reported a heap-use-after-free in the old loop condition. Regression coverage in `testSolarEclipseRefinement` forces the owner vector to reallocate during iteration and verifies that the saved sample count remains usable.

Validation: `stelMain` and `testSolarEclipseRefinement` built with Qt 6.11.2 and GCC 15.3.0. CTest passed (1/1). The sanitizer reproduction was a minimal vector harness; the full eclipse calculation was not run under ASan.
