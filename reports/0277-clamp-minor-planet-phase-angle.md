# Clamp the minor-planet phase-angle cosine

**Severity: Medium**

## Defect

`MinorPlanet::getVMagnitude` computes a phase-angle cosine from squared heliocentric distances using `float`. For valid, nearly aligned observer and minor-planet positions, rounding can put the result above 1. `acos` then returns NaN, which contaminates the phase-dependent magnitude calculation. A regression case using the same `Vec3d` distance and float conversion sequence as the source reproduces a cosine greater than 1.

## Fix

Pass the computed cosine through `StelUtils::clampedAcos` before calculating the phase angle. Add a regression case for the source's float-precision cosine calculation, checking that raw `acos` is NaN and the shared helper returns zero.

## Validation

- `testComputations testClampedAcos`: passed, including the reproduced minor-planet cosine calculation.
- CTest `testComputations`: passed (1/1).
- `testComputations` built successfully; its dependencies compiled the modified `MinorPlanet.cpp`.
