# Avoid overflow when merging Sky Culture time ranges

**Severity: Medium**

`updateLocationAfterMerge()` subtracted signed `int` years to decide whether an interval extended before or after a merged range. Valid `INT_MIN` and `INT_MAX` endpoints can overflow those differences and select the wrong merge case, discarding part of the original time span.

The method now compares interval endpoints directly. The regression test merges `[0, 10]` into an intersecting `[INT_MIN, INT_MAX]` location and verifies that the two remaining ranges are `[INT_MIN, -1]` and `[11, INT_MAX]`.

Validation: `SkyCultureMaker-static` built. The `testScmSCLoader` extreme-range merge case passed in CTest. The full CMake test target rebuild is blocked by an unrelated existing `SearchDialog.cpp` error (`StelJsonParser::writeAtomically` is undeclared); the test was linked against the current plugin archive and the existing `stelMain` archive.
