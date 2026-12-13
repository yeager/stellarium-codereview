# Validate custom spheric-mirror grids

**Severity: Medium**

The custom distortion loader asserted that `QFile::error()` was nonzero after opening a file, and asserted that `QTextStream` was not OK after reading each vertex. Both conditions were inverted. A valid custom grid therefore aborted debug builds. In release builds, a missing or malformed file could leave the grid dimensions uninitialized and feed them into allocation and indexing.

The loader now parses the complete file before allocating mesh arrays. It rejects nonpositive dimensions, more than one million vertices, truncated input and non-finite values. Invalid files fall back to the generated distortion grid.

## Validation

- Reproduced both inverted assertions against the valid-file and successful-read states.
- Added parser tests for a valid grid, truncated vertex data and excessive dimensions.
- Built `testComputations` and `stellarium`.
- `testSphericMirrorDistortionGridInput`: 3 passed, 0 failed.
- Full `testComputations`: 31 passed, 0 failed.
