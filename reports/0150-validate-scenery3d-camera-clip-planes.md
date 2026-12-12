# Validate Scenery3D camera clip planes

## Finding

`SceneInfo::loadByID()` converted `camNearZ`, `camFarZ`, and `shadowDistance` without checking conversion or range. Invalid text became zero. A zero near plane makes the cascaded-shadow calculation divide by zero, producing infinite and NaN frustum split values; an invalid shadow distance can also put the shadow far plane at or behind the near plane.

## Change

Require finite clip values with `near > 0` and `far > near`. Keep the established defaults when the camera range is invalid, clamp shadow distance to the camera far plane, and use that far plane when the shadow value is invalid or too close.

## Validation

Built `Scenery3d-static` and `testSceneCameraClipPlanes` with Qt 6.11.2. Tests cover a valid range, invalid near and far values, invalid shadow distance, and clamping; 7 passed, 0 failed including Qt setup and cleanup. `git diff --check` passed.
