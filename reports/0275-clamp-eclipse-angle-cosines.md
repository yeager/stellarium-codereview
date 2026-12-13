# Clamp solar eclipse direction cosines before `acos`

**Severity: Medium**

## Defect

The atmosphere models calculate the angular separation of the Sun and Moon with `acos` of the dot product of normalized direction vectors. Floating-point normalization and multiplication can round the dot product slightly outside `[-1, 1]`. `acos` then returns NaN, which contaminates the solar eclipse visibility calculation.

A reproduced normalized vector had a self-dot product of `1.0000000000000002`; the raw `acos` result was NaN.

## Fix

Add a shared `StelUtils::clampedAcos` helper and use it in the Preetham, Lightweight, and ShowMySky atmosphere implementations. Add regression coverage for values immediately outside both domain limits and for the reproduced normalized vector.

## Validation

- `testComputations testClampedAcos`: passed (3 QtTest cases including setup and cleanup).
- `ctest -R '^testComputations$'`: passed (1/1).
- `testComputations` and `stelMain` compiled successfully with the configured Qt 6.11.2 / GCC 15.3.0 build. Existing deprecation and cast warnings were emitted elsewhere in the source.
