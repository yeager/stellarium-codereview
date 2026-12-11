# Refine asymmetric lunar distance extrema

## Defect

`PlanetaryEventsMgr::refineMoonApogeePerigee()` chose which half of the time bracket to keep by comparing only the distances at its endpoints. That comparison can discard the true extremum when the distance curve is asymmetric. A synthetic unimodal curve with its minimum at `0.8` on `[0, 1]` made the old method converge away from the minimum; the new regression failed before the fix.

## Change

Use ternary search on the bracket, comparing two interior samples per iteration. The same routine handles both perigeum minima and apogeum maxima and stops at the existing one-minute precision. The production moon-distance refinement now uses this tested helper.

## Verification

- Regression cases for asymmetric minimum and maximum both pass after the change; the minimum case failed before it.
- Built `TimeNavigator-static` and `testTimeNavigatorExtremum` with Qt 6.11.2 and GCC 15.3.0.
- Full CTest suite: 48/48 passed.
- Tests validate the refinement algorithm with synthetic unimodal functions; no comparison against an external lunar ephemeris was performed.

No screenshot is needed for this numerical change.
