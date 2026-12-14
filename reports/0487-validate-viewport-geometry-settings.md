# 0487: Validate viewport geometry settings

Severity: Low

The saved viewport center coordinates were accepted even when they were NaN or infinity, which propagates invalid screen coordinates through projection transforms. The saved field-of-view diameter also accepted non-finite, zero, or negative values; the projector uses it to calculate pixels per radian, so these values can corrupt rendering or cause division by zero.

Use the viewport midpoint for non-finite center coordinates. Require a positive finite FOV diameter and fall back to the viewport's shorter dimension, or one pixel if that fallback is also invalid.

Validation: `stelMain` built successfully. `testViewportGeometrySettings` passed 4/4 QtTest cases for center coordinates and FOV diameter fallbacks.
