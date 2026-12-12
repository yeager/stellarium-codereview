# Scale movement durations once

## Defect

`autoZoomIn()` and `autoZoomOut()` divided their duration by `movementsSpeedFactor` before calling transition methods. Those methods divided it again. A speed factor of 2 therefore made transitions four times shorter; 0.5 made them four times longer.

## Change

Apply the movement speed factor once when starting each movement or zoom transition. The shared helper keeps the duration calculation consistent across J2000, object, Alt-Azi, and zoom transitions.

## Verification

- Regression tests cover speed factors 0.5, 1, and 2.
- The focused `testMovementDuration` executable passes.
- All 54 CTest tests pass.
- The full `buildTests` target builds with Qt 6.11.2 and GCC 15.3.0.

No screenshot is needed for this timing calculation.
