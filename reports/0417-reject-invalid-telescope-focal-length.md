# Reject invalid telescope focal lengths

**Severity: Medium**

Oculars accepted telescope focal lengths from its settings file without validation. `Ocular::actualFOV()` divides by that value, and `zoomOcular()` sends the result to the movement manager. A zero value produces an infinite field of view that is clamped to the maximum; a NaN value can propagate through the view animation and leave the current field of view non-finite when the ocular is activated.

The settings loader now rejects non-finite or non-positive telescope focal lengths. Oculars already skips invalid telescope entries and disables itself if no valid telescope remains.

Regression coverage exercises the settings loader with valid, zero, negative, infinite, and NaN focal lengths. Validation: built `Oculars-static` and `testTelescopeValidation` with Qt 6. CTest passed (1/1).
