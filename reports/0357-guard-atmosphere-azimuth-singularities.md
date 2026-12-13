# Guard atmosphere azimuth singularities

**Severity: Low**

Both lightweight-atmosphere fragment shaders divided by the product of the horizontal view and sun vector lengths before calling `acos`. At zenith or nadir, either horizontal vector can be zero. The division then produces NaN, which reaches the atmosphere texture coordinates in both the visible render and luminance probe.

Use one shared GLSL function that returns a deterministic zero azimuth when either horizontal squared length is at most `1e-12`. The ordinary nonzero case retains the clamped `acos` calculation.

## Validation

- An offscreen OpenGL regression test covers a vertical view, an overhead sun, and a regular 90-degree azimuth.
- The regression test failed with the original shader expression for both zero-vector cases.
- `testAtmosphereAzimuth`: passed with the fix.
- `testAtmosphereAzimuth` target and `stelMain`: built successfully.
- `git diff --check`: passed.
