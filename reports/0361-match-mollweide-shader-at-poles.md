# Match the Mollweide shader near the poles

**Severity: Medium**

The CPU Mollweide projection uses a pole-aware Newton initial estimate for `|sin(delta)| > 0.9`, but the forward GLSL transform always started from `asin(sin(delta))`. Near the poles, its five iterations could leave GPU-projected geometry at a different vertical coordinate from the CPU projection.

The offscreen shader test reproduced this at `sin(delta) = -0.999999`: CPU `y = -1.41409`, shader `y = -1.41059`. Use the same pole-aware initialization and iteration in the shader.

## Validation

- Before the fix, `testMollweideShader` failed at `sin(delta) = 0.999999`.
- After the fix, `QT_QPA_PLATFORM=offscreen testMollweideShader`: 3 passed, 0 failed. It compares CPU and GLSL results at four near-pole values in both hemispheres.
- `testStelProjector`: 14 passed, 0 failed.
- `git diff --check`: passed.
