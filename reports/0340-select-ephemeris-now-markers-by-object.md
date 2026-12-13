# Select ephemeris now markers by object

**Severity: Medium**

The current-position markers in multi-object ephemerides used `i * (pointCount / objectCount)` to choose one list entry per object. This assumes every object contributes the same number of points. When invalid orbit dates are skipped, the selected entries can belong to the same object, leaving another object's current position unmarked.

Select the first list index for each contiguous object group instead. The regression test uses groups of four and three points and verifies their starts are indices 0 and 4.

## Validation

- `testEphemerisLineSegments`: passed, including unequal object point counts.
- `stelMain` and the focused test target built successfully.
- `git diff --check`: passed.
