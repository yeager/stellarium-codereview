# Preserve light pollution in serialized locations

**Severity: Medium**

## Finding

`StelLocation::serializeToLine()` writes light pollution as a floating-point luminance. `createFromLine()` treated the same field only as a Bortle index. Reloading a serialized location therefore replaced its luminance with the default when the decimal value could not be parsed as an integer.

## Fix

Parse decimal or exponent-form values as luminance while keeping integer values compatible with Bortle-index location catalogs. Serialize luminance with enough digits for a float round trip and include a decimal marker for integer-valued luminance.

## Validation

The regression test failed before the fix: luminance `0.0006546497` reloaded as `0.00005170877`. After the fix, serialized fractional and integer luminance values round-trip, and an integer Bortle index still maps to the expected luminance. Built `testLocationDistance`; the focused regression and complete test target passed.
