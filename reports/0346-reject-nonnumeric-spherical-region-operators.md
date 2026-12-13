# Reject non-string spherical-region operators

**Severity: Medium**

`SphericalRegionP::loadFromQVariant()` used `Q_ASSERT` to check the operator type in nested region lists. A numeric operator value therefore aborted Debug builds instead of producing the parser's documented `std::runtime_error`. `testUnknownRegionOperatorsAreRejected` reproduced the abort with a nested numeric value.

Replace the assertions with an explicit type check and throw the same parse error used for invalid top-level operator values.

## Validation

- Before the fix, `testStelSphereGeometry` aborted in `testUnknownRegionOperatorsAreRejected` at the assertion.
- After the fix, `testStelSphereGeometry`: passed.
- The target built successfully; `git diff --check`: passed.
