# 0473: Reject non-finite FOV inputs

Severity: Low

The movement manager accepted non-finite values through `setFov()`, `zoomTo()`, `setMaxFov()` and `setUserMaxFov()`. Comparison-based clamps do not reject NaN, allowing an invalid field of view to reach projection state or remain as an active zoom target.

Ignore non-finite values at these entry points and leave the current FOV state unchanged.

Validation: `stelMain` built successfully. `testMovementFovInput` passed 4/4 QtTest cases for finite and non-finite inputs.
