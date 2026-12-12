# Bound trigonometry in navigational azimuth calculations

Severity: Medium

The NavStars calculator derived azimuth with `acos(cosAzimuth)` without limiting the argument. Near the zenith, roundoff can make the mathematically valid value slightly larger than 1; a reproducible valid case produced 1.00219. `acos()` then returns NaN, which contaminates the displayed navigational azimuth. The same calculation also divides by zero at the exact zenith or nadir, where azimuth is undefined.

The horizontal-position calculation now clamps the altitude and azimuth cosine inputs to [-1, 1] and assigns azimuth zero at the singular zenith and nadir. Azimuth is normalized to [0, 2π).

The NavStars tests cover the reproduced near-zenith case, exact zenith and nadir, and the existing Vega almanac result. All 5 QtTest entries pass, and the NavStars plugin and test target build under Qt 6.11.2 / GCC 15.3.0.
