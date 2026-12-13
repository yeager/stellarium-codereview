# Bound hyperbolic eccentric anomaly iterations

**Severity: Low**

The hyperbolic branch of `KeplerOrbit::eccentricAnomaly()` used an unbounded iteration. For a finite mean anomaly such as `1e308`, the initial expression `2.0 * abs(M)` overflows, and subsequent calculations become non-finite. The convergence comparison then remains false and the function loops forever.

Initialize with `asinh(M/e)`, which avoids the overflowing intermediate, and cap refinement at 50 iterations. If an update is non-finite, keep the last finite estimate and return it.

Validation: the prior implementation was reproduced as a hang for `e = 1.5`, `M = 1e308`. The updated production translation unit was compiled with configured project flags. `testSiderealTime`: 7 passed, including the new large-anomaly regression.
