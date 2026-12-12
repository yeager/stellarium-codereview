# Include maximum mesh boundaries in height queries

**Severity: Low**

## Finding

`Heightmap::initGrid()` assigns triangles touching the mesh maximum to the last grid cell, but `getSpace()` computed index `GRID_LENGTH` for a query exactly at the maximum coordinate and returned no cell. Height queries on outer mesh edges therefore returned the null height instead of the triangle surface.

## Change

Reject coordinates outside the mesh bounds, then clamp exact maximum-edge indices to the final grid cell. Add checks for vertices on both maximum axes.

## Verification

- Before the fix, the regression returned the configured null height `-5` at a mesh vertex whose height was `2`.
- Built `Scenery3d-static` and `testHeightmap` with Qt 6.11.2 and GCC 15.3.0.
- All three `testHeightmap` cases passed after the fix.
