# Fall back from invalid spherical mirror projector positions

**Severity: Medium**

The spherical mirror calculator normalizes the projector position relative to the mirror. If the configured projector is at or within one mirror radius of the mirror, the resulting vector has a squared length of at most 1. A coincident position produces a zero vector, and normalizing it contaminates the mirror transform with nonfinite values.

The calculator now detects nonfinite or too-short projector vectors and uses a finite fallback position before normalization. Regression coverage sets the projector and mirror positions to the same point and verifies that the transformed coordinates remain finite.

Validation: the calculator and Qt 6 test target built in an isolated workspace; all test cases passed. The full `stelMain` target could not complete because an unrelated existing `SearchDialog.cpp` call to `StelJsonParser::writeAtomically` is undeclared in this checkout.
