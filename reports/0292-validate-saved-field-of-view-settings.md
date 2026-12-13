# Validate saved field-of-view settings

**Severity: Medium**

The movement manager loads `navigation/min_fov`, `navigation/max_fov`, and `navigation/init_fov` directly from settings. A malformed setting converts to zero; non-finite values can also pass through. The initial FOV is copied to the projector before limits are applied, while invalid min/max combinations can make subsequent `qBound` operations inconsistent. This can leave the projection with a zero, non-finite, or out-of-range field of view at startup.

Startup now replaces invalid minimum and maximum limits with defaults and clamps the initial FOV to the validated range. Non-finite or non-positive initial values use the default initial FOV.

## Validation

- `testMovementFovSettings`: 6 passed, 0 failed.
- Built `stelMain`, `stellarium`, and `testMovementFovSettings`.
