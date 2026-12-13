# Reject invalid vertex-array primitive types

**Severity: Medium**

The `StelVertexArray` stream extractor accepted any unsigned integer as a primitive type. A serialized value outside the supported OpenGL primitive range left the object with an invalid enum while the stream still reported success. Triangle iteration has no matching case for such a value, so malformed geometry was silently skipped.

Reject values above `TriangleFan` with `ReadCorruptData` and preserve the destination primitive type.

## Validation

- Regression test failed before the fix: the stream status remained `Ok` for primitive type 255.
- `testStelVertexArray`: passed after the fix.
- `git diff --check`: passed.
