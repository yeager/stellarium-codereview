# Bound satellite orbit update slot conversion

**Severity: Medium**

When the simulation date moves, `Satellite::computeOrbitPoints()` divided the elapsed seconds by the configured segment duration and converted the result directly to `int`. The segment duration can be 1 second. A time jump greater than about 68 years then exceeds `INT_MAX`; the out-of-range conversion can yield a non-positive slot count, so the orbit point history is left at its old epoch.

Compare the elapsed slot count against the bounded orbit segment count in `double` before converting. If the time jump exceeds the displayed history, recompute the full orbit window. Apply the same logic when time moves backward. The regression test covers a 100-year jump, a segment-count overflow case, ordinary updates, and invalid input.

## Validation

- `testSatellites`: passed.
- `Satellites-static` and the focused test target built successfully.
- `git diff --check`: passed.
