# Preserve OBJ coordinate parse failures

Severity: Low

When an OBJ `v` record included its optional fourth coordinate, or a `vt` record included its optional third coordinate, parsing a valid optional value replaced the parse result for the required coordinates. Thus `v invalid 0 0 1` and `vt invalid 0 1` were accepted, and the loader generated geometry from an invalid coordinate.

Keep the required-coordinate parse result when validating the optional value. Reject the record if either required or optional coordinates fail to parse. Add regression cases for both record types.

Validation: Before the fix, both new regression cases failed because `StelOBJ::load()` returned success. After the fix, `stelMain` built and all 21 `testStelOBJ` QtTest entries passed with Qt 6.11.2 / GCC 15.3.0.
