# 0485: Keep the mirror mesh valid at short heights

Severity: Low

The spherical-mirror mesh row count was truncated directly from viewport height and triangle spacing. With the accepted maximum spacing of 256 pixels and a viewport shorter than about 222 pixels, the count became zero. The row step then divided by zero and the mesh rendered no triangles.

Clamp the generated row count to at least one while preserving the existing spacing calculation for larger viewports.

Validation: `stelMain` built successfully. `testSphericMirrorViewportSettings` passed 6/6 QtTest cases, including short viewports at the maximum spacing.
