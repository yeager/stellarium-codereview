# 0475: Validate the screen button scale

Severity: Low

The screen button scale property and startup setting bypassed the View dialog's 10–500% limits. A non-finite value flowed into toolbar button geometry and could invalidate the layout.

Clamp finite values to the dialog's range. If a setter receives NaN or infinity, keep the current scale.

Validation: `stelMain` built successfully. `testScreenButtonScale` passed 4/4 QtTest cases for range limits and non-finite inputs.
