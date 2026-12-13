# Reject invalid Oculars lens multipliers

**Severity: Medium**

Oculars loaded lens multipliers from settings without validation. A zero multiplier makes `Ocular::actualFOV()` divide by zero. The resulting infinite field of view is clamped to the maximum, so selecting that lens and activating an ocular zooms out to 180 degrees.

`Lens::lensFromSettings()` now rejects nonpositive and nonfinite multipliers and leaves the lens out of the loaded list. Regression coverage loads settings containing zero, negative, infinite, NaN, and malformed values, and accepts a positive finite multiplier.

Validation: built `Oculars-static` and `testLensValidation` with Qt 6. CTest passed (1/1).
