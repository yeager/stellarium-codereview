# 0447 — Normalize invalid movement durations

**Severity: Medium**

Movement commands divide by the requested duration to calculate animation speed. A negative duration produces negative progress, so the view moves away from its target and the automatic move never completes. Infinite and NaN durations also produce invalid progress.

`scaleMovementDuration()` now maps negative and non-finite durations to zero, which completes the requested move immediately. Existing movement-speed-factor handling remains in place.

## Validation

- Reproduced with `core.moveToRaDec("12h", "30d", -1)`: after 0.5 seconds the view was at RA 75.45°, Dec −23.27°, away from the requested RA 180°, Dec 30°.
- Compiled `StelMovementMgr.cpp` and `testMovementDuration.cpp`, updated the `stelMain` archive, and relinked Stellarium and `testMovementDuration`.
- Ran `testMovementDuration`: PASS; duration checks cover zero, negative, positive infinity, negative infinity, and NaN.
- Ran `tests/runtime/script-negative-movement-duration.py`: PASS; the view reached RA 180°, Dec 30°.
- Applied the patch to a clean copy of the preceding patch state.
