# Reject unknown spherical-region operators

## Finding

An unrecognized region operator reached `Q_ASSERT(0)`. Debug builds aborted on malformed input; release builds returned an empty region, hiding the invalid descriptor. Non-string operator tokens followed the same path.

## Fix

Check the operator token type and throw `std::runtime_error` for unsupported operators.

## Validation

Added cases for an unknown string operator and a numeric operator token. Both failed before the fix by returning an empty region in the release build. The complete `testStelSphereGeometry` suite passes: 29 passed, 0 failed.
