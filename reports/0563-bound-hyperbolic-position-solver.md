# Bound the hyperbolic position solver

**Severity: Medium**

`KeplerOrbit::InitHyp()` initialized its iteration with `log(2*abs(M)/e + 1.85)` and had no iteration limit. For a finite mean anomaly such as `1e308`, the intermediate `2*M` overflows, the initial estimate becomes infinity, and subsequent updates become NaN. The convergence comparison can then never succeed. This method is used directly by hyperbolic position calculations; the earlier bound in `eccentricAnomaly()` does not cover that path.

The solver now starts at `asinh(M/e)`, stops after 50 iterations, and exits if an update is non-finite. A regression test exercises `positionAtMeanAnomalyInVSOP87Coordinates()` with an extreme finite anomaly and checks that all returned coordinates are finite.

Validation: `testSiderealTime` built with Qt 6.11.2 and GCC 15.3.0. All eight QtTest cases passed, including the new position-path regression.
