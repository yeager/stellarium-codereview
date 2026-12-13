# Prevent zero-sized ShowMySky render targets

**Severity: Medium**

After nonpositive ShowMySky resolution settings were guarded, very large positive factors could still reduce a positive viewport dimension to zero. A zero-sized render target or viewport can prevent the atmosphere from rendering.

Clamp reduced dimensions to at least one pixel when the viewport dimension is positive. Use the same calculation for render-target allocation and the GL viewport.

## Validation

- `testAtmosphereResolution`: 5 passed, 0 failed, including small viewports and large reduction factors.
- `stellarium` and the test target built successfully.
- `git diff --check`: passed.
