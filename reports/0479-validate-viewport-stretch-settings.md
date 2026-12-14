# 0479: Validate viewport stretch settings

Severity: Low

The `projection/width_stretch` setting was loaded without validation when switching away from Cylinder Fill. NaN, infinity, or a non-positive value could enter projector transforms and produce invalid screen coordinates or division by zero.

Sanitize loaded values and setter input, retaining the current finite stretch for non-finite inputs and clamping finite values to a positive minimum.

Validation: `stelMain` built successfully. `testViewportStretchSettings` passed 5/5 QtTest cases for finite, non-positive, and non-finite values.
