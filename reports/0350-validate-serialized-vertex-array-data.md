# Validate serialized vertex-array data

**Severity: Medium**

The `StelVertexArray` stream extractor accepted indices that were outside the vertex or attribute arrays, incomplete triangle lists, and undersized texture or color arrays. Triangle traversal uses indexed `QVector::at()` access, so an invalid index can abort a Debug build and produce invalid geometry in other builds.

Deserialize into a temporary array, validate the primitive-specific triangle count and every referenced vertex/attribute, and assign to the destination only when the record is valid. Invalid records set `ReadCorruptData`.

## Validation

- Regression test failed before the fix: index 3 was accepted for a three-vertex array.
- Regression test confirms a failed read leaves the destination unchanged.
- `testStelVertexArray`: passed.
- `git diff --check`: passed.
