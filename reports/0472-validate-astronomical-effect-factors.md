# 0472: Validate astronomical effect factors

Severity: Low

The aberration and parallax factors were loaded from settings without finite checks. Their public setters used comparison-based clamps, which allow NaN to pass through into the position calculations.

Use the existing factor ranges for finite values. Replace non-finite startup settings with the default value, and preserve the current value when a setter receives NaN or infinity.

Validation: `stelMain` built successfully. `testAstroEffectFactors` passed 4/4 QtTest cases for range clamps and non-finite fallback behavior.
