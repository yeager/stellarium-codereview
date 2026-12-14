# 0488: Keep the mirror mesh valid at narrow widths

Severity: Low

The spherical-mirror grid column count was truncated directly from viewport width and triangle spacing. With the accepted maximum spacing of 256 pixels and a viewport narrower than 128 pixels, the count became zero. The grid then had no horizontal cells, so the spherical-mirror image rendered blank.

Clamp the generated column count to at least one while preserving the existing spacing calculation for wider viewports.

Validation: `stelMain` built successfully. `testSphericMirrorViewportSettings` passed 7/7 QtTest cases, including narrow viewports at the maximum spacing.
