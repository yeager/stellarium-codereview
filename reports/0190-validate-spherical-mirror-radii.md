# Validate spherical mirror radii

**Severity: Medium**

## Finding

The spherical mirror calculator reads mirror and dome radii from settings and divides by both values without validation. A zero radius creates infinities during construction; retransform can then return success with non-finite coordinates, which are used to build the viewport distortion mesh.

## Change

Replace non-positive or non-finite radius settings with the existing default values before calculating the mirror geometry.

## Verification

- Built `stelMain` and `testSphericMirrorCalculator` with Qt 6.11.2 and GCC 15.3.0.
- The new regression test sets both configured radii to zero and verifies that the transformed position is finite.
- The tangent-ray derivative regression also passed.
