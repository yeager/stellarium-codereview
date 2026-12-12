# Handle short line arrays during discontinuity checks

## Finding

For unindexed `LineLoop` and `LineStrip` arrays, a vertex count below two caused the unsigned `limit - 1` loop bound to wrap. Empty or one-vertex arrays could then be indexed as if they contained thousands of vertices.

## Change

Return an empty result for these line primitives when fewer than two vertices are present.

## Validation

Built `testStelVertexArray` with Qt 6.11.2. The targeted test passed for empty and one-vertex `LineLoop` and `LineStrip` arrays.
