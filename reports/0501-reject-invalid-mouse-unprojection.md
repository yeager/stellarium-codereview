# Reject invalid mouse unprojection results

**Severity: Low**

## Defect

`StelProjector::unProject()` returns `false` for screen points outside projections such as the orthographic disk, but still writes a clamped direction to its output parameter. `StelCore::getMouseJ2000Pos()` ignored the return value. Consumers could therefore display coordinates at the projection edge or create and remove custom markers at a position the pointer did not select.

## Fix

Add `tryGetMouseJ2000Pos()` to preserve the unprojection status through the refraction correction. Pointer Coordinates and custom marker add/remove actions now skip invalid positions. Shift+Alt+RightClick marker clearing remains available regardless of pointer position.

## Validation

- Build `stelMain` — passed.
- Build `testStelProjector` — passed.
- `testStelProjector` — 16 test cases passed, including a regression test where a failed unprojection still writes a clamped direction.
- Patch application check against the post-0500 baseline — passed.
