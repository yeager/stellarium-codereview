# Reject unsupported region operators on Qt 6

## Finding

On Qt 6, `INTERSECTION` and `SUBTRACTION` are not implemented. The loader logged a warning but returned the first operand, silently producing the wrong region.

## Fix

Throw `std::runtime_error` for these operations in Qt 6 builds. Qt 5 continues to use the existing implementations.

## Validation

Added valid-arity intersection and subtraction cases. Both failed before the fix because the loader returned a region. The Qt 6 focused cases now throw as expected. The complete `testStelSphereGeometry` suite passes: 31 passed, 0 failed.
