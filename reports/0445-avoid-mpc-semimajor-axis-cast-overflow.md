# 0445 — Avoid overflow in MPC semimajor-axis classification

**Severity: Medium**

The minor-planet MPC parser accepts finite semimajor-axis values and later casts the value to `int` to classify 39.x AU plutinos. A fixed-width input such as `1e308` is finite but outside the representable `int` range; converting it has undefined behavior during import.

The classification now compares the double directly against `[39, 40)`. This preserves the previous result for positive values that truncate to 39 without converting large values to integers.

## Validation

- A UBSan harness reproduced `float-cast-overflow` at the former conversion for a 152-character MPC record containing `1e308` in the semimajor-axis field.
- Compiled `SolarSystemEditor.cpp` and the SolarSystemEditor test source, updated the plugin archive, and relinked `testSolarSystemEditor`.
- Ran `testSolarSystemEditor testMpcOrbitalNumbersMustBeFinite`: PASS. The test covers 39.0, 39.5, the representable value immediately below 40, adjacent out-of-range values, and `1e308`.
- Applied the patch to a clean copy of the preceding patch state.
