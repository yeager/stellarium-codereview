# Parse Scenery3D transform matrices atomically

## Finding

`SceneInfo::loadByID()` converted each `obj2grid_trafo` field directly into the live matrix. When a field was malformed, `QVariant::toDouble()` returned zero and the rest of the matrix was still applied. A typo in a scale or rotation field could collapse an axis or make the transform singular, corrupting the loaded scene geometry.

## Change

Parse all 16 fields into a temporary array and accept the matrix only when every value is finite and numeric. Invalid input leaves the default identity matrix in place, matching the existing behavior for a wrong field count.

## Validation

Built `Scenery3d-static` and `testSceneTransform` with Qt 6.11.2. Tests cover a valid transform, a malformed field with unchanged output, a non-finite value, and the wrong field count; 5 passed, 0 failed including Qt setup and cleanup. `git diff --check` passed.
