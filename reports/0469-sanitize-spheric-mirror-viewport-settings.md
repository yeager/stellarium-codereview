# 0469: Sanitize spherical mirror viewport settings

Severity: Low

The spherical mirror viewport accepted non-finite values for its distortion FOV, triangle size, viewport center and FOV diameter. NaN bypasses the existing comparison-based clamps. A NaN triangle size reaches floating-point-to-integer grid calculations, while the other values propagate into projection and texture coordinates.

Replace non-finite values with their existing defaults before clamping or calculating the distortion mesh.

Validation: `stelMain` built successfully. `testSphericMirrorViewportSettings` passed 5/5 QtTest cases for NaN, infinity, defaults and range clamps.
