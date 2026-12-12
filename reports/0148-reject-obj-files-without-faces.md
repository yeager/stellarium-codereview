# Reject OBJ files without faces

## Finding

`StelOBJ::load()` accepted empty files, vertex-only files, and objects with no faces. Post-processing then divided the accumulated centroid by a zero index count; the empty-file case logged a centroid of `[nan, nan, nan]` while reporting a successful load.

## Change

Reject OBJ input with an empty face-index list before post-processing. This keeps incomplete geometry from producing invalid centroids and bounding boxes.

## Validation

Added regression cases for an empty file, vertices without faces, and an empty object. Before the fix, all three cases loaded successfully and logged a NaN centroid. After the fix, `testStelOBJ` reported 16 passed, 0 failed. Built `stelMain` and the test target with Qt 6.11.2. `git diff --check` passed.
