# Reject invalid script rates and bound movement duration

**Severity: Medium**

`core.setScriptRate(0)` was accepted. It set the simulation time rate and movement speed factor to zero. A subsequent positive script rate divided by the previous zero rate; `StelCore` rejected the resulting non-finite time rate, leaving the simulation paused. Movement commands issued while the factor was zero also received an infinite duration and never completed.

Reject nonpositive and non-finite script rates, and reject an invalid current rate before computing the scale factor. Make movement duration scaling tolerate zero or non-finite factors and use the magnitude for reverse time rates. The regression test covers zero, negative, infinite, and NaN factors.

## Validation

- `testMovementDuration`: passed.
- `testMovementDuration` target built successfully, including `stelMain`.
- `git diff --check`: passed.
