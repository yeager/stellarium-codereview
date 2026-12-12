# Handle the zenith endpoint in lightweight atmosphere layers

Severity: Medium

The lightweight atmosphere mesh starts at a solar elevation of π/2. For a light source exactly at the zenith, `lower_bound()` returned the first layer, and the code used that same iterator for both interpolation endpoints. The resulting alpha was `(elevation - elevation) / (elevation - elevation)`, or NaN. That value is passed to OpenGL as the constant blend alpha and also contaminates the FBO brightness scale.

Layer selection now treats elevations at or above the top layer as that layer with alpha zero. The interpolation logic is in a small helper so zenith, lower-boundary, and interior cases can be tested without an OpenGL context.

Validation: `stelMain` and `testAtmosphereLayerSelection` built with Qt 6.11.2 / GCC 15.3.0. All 5 helper test entries passed, including finite alpha at zenith and the interior interpolation result.
