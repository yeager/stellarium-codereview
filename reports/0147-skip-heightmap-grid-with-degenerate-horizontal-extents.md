# Skip heightmap grids with degenerate horizontal extents

## Finding

`Heightmap::setMeshData()` divided triangle coordinates by the mesh XY range while building its grid without checking that both ranges were positive. A valid indexed triangle with all X coordinates equal produced NaN during grid-index conversion; UBSan reported the conversion from NaN to `int` in `VecMath.hpp`.

## Change

Skip grid construction when either horizontal range is not positive, clear any previous grid, and let height queries return the configured null height when no grid exists.

## Validation

Reproduced the failure with an X-degenerate triangle under `-fsanitize=undefined,float-cast-overflow`. The reproducer passed after the fix with no sanitizer report. Built `Scenery3d-static` and `testHeightmap` with Qt 6.11.2. Tests cover zero X and zero Y ranges; 4 passed, 0 failed including Qt setup and cleanup. `git diff --check` passed.
