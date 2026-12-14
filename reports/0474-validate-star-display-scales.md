# 0474: Validate star display scales

Severity: Low

The star relative scale, absolute scale and twinkle amount accepted arbitrary values from settings and public setters. Negative absolute scale makes the fractional-power star-size calculation return NaN; non-finite values also propagate into star rendering.

Clamp finite values to the ranges used by the View dialog and preserve the current value when a setter receives NaN or infinity. Initialize twinkle amount to its configured default so invalid saved data falls back consistently.

Validation: `stelMain` built successfully. `testStarDisplaySettings` passed 4/4 QtTest cases for supported bounds and non-finite values.
