# Guard zero vectors in map projections

**Severity: Low**

## Defect

Hammer, Cylinder, Mercator, Sinusoidal, and Miller divided by the input vector length without guarding zero. For a zero vector, Hammer returned success with NaN coordinates; the other projections returned failure after writing NaN coordinates. `projectInPlace()` still uses the transformed coordinates after a failed forward transform, so the NaNs could reach screen-space calculations.

## Fix

Reject zero or non-finite vector lengths before division and write a finite, clipped sentinel. Add the same zero-length guard to each GLSL transform.

## Validation

- Build `stelMain` — passed.
- `testStelProjector` — passed, including zero-vector coverage for all five projections. The default CMake link command failed on an unrelated static-library ordering issue (`Vts.cpp` could not resolve `CLIProcessor::argsGetOptionWithArg`); the generated link command succeeded with `libstelMain.a` appended, and the complete test suite passed.
