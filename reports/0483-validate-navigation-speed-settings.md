# 0483: Validate navigation speed settings

Severity: Low

The configured keyboard movement and zoom speeds were loaded without validation. A NaN or infinity value reached camera motion calculations when navigation keys were pressed and could make the view direction or field of view invalid. Negative values also reversed the configured direction.

Keep finite non-negative values and replace negative or non-finite settings with the existing default speed.

Validation: `stelMain` built successfully. `testNavigationSpeedSettings` passed 4/4 QtTest cases for zero, positive values, negative input, NaN, and positive and negative infinity.
