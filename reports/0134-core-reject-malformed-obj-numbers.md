# Reject malformed OBJ numeric tokens

## Finding

OBJ numeric parsing accepted a valid numeric prefix without requiring the whole token to parse. For example, `1junk` could be read as `1`. Float parsing also accepted non-finite values. Optional vertex and texture `w` fields ignored parse failures and then inspected an uninitialized local value.

## Change

Require full-token numeric conversion and finite floating-point values in OBJ integer and float parsing. Initialize and validate optional `w` fields before using them.

## Validation

Built `testStelOBJ` with Qt 6.11.2. All 13 tests passed, including suffix text in vertex and face values, a non-finite vertex, malformed optional `w` fields, and existing face-index cases.
