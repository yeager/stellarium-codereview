# 0471: Sanitize viewport offsets

Severity: Low

The startup configuration and public viewport-offset setters accepted non-finite percentages. The movement manager's range clamp uses comparisons that do not replace NaN, so the value could reach projector-center calculations and invalidate rendering.

Replace non-finite offsets with zero and clamp finite values to the supported range of −50% to +50%. Apply the same rule when loading settings, animating offsets and setting them directly.

Validation: `stelMain` built successfully. `testViewportOffset` passed 4/4 QtTest cases for NaN, infinities, finite values and range limits.
