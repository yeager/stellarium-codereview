# Reject zero orthographic directions

**Severity: Medium**

`StelProjectorOrthographic::forward()` divided by the input vector length without checking for zero. A zero direction therefore produced NaN x/y coordinates while the method returned `true`, allowing invalid screen coordinates to reach rendering. The GLSL transform had the same division by zero.

Reject zero or non-finite CPU input with an outside-view sentinel, and return the matching sentinel from GLSL for zero-length input.

## Validation

- Before the fix, the updated `testStelProjectorOrthographic` failed because the zero vector was reported visible.
- After the fix, `testStelProjectorOrthographic`: 3 passed, 0 failed.
- `testStelProjector`: 14 passed, 0 failed.
- The regression also checks that the CPU result is finite and marked outside the view.
