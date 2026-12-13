# Validate the ShowMySky resolution setting

**Severity: Medium**

ShowMySky read `landscape/atmosphere_resolution_reduction` directly into `atmoRes`. With a value of zero, `resizeRenderTarget()` divided the viewport dimensions by zero during module setup. Negative values also produced invalid render-target dimensions.

Fall back to full resolution for nonpositive settings and preserve positive configured values.

## Validation

- `testAtmosphereResolution`: 4 passed, 0 failed, including zero and negative settings.
- `stellarium` and the updated test target built successfully.
- `git diff --check`: passed.
