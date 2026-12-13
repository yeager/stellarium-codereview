# Clamp planetary phase and elongation cosines

**Severity: Medium**

## Defect

Planet phase and elongation angles use the cosine rule on squared distances. Round-off can push the resulting cosine outside `[-1, 1]`, making `acos` return NaN. The phase-magnitude calculation also uses the raw cosine in `sqrt(1 - cos_chi * cos_chi)`, so the same rounding can make the calculated magnitude NaN. A reproduced pair of collinear heliocentric positions yields a cosine of `1.0000000000000004` in the source expression.

## Fix

Clamp the cosine before evaluating phase-dependent magnitude terms, and use `StelUtils::clampedAcos` in planetary phase-angle, elongation, and aberrated elongation calculations. Add the reproduced double-precision geometry to the numerical regression test.

## Validation

- `testComputations testClampedAcos`: passed, including the reproduced planetary position expression.
- CTest `testComputations`: passed (1/1).
- `testComputations` built successfully; its dependencies compiled the modified `Planet.cpp`.
