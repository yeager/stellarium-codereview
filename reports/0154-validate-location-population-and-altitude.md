# Validate location population and altitude fields

## Finding

`StelLocation::createFromLine()` converted population and altitude fields directly to `int`. Failed, non-finite, or out-of-range values could silently become zero or invoke undefined behavior during floating-point-to-integer conversion. The serialized location is used both by the location database loader and by observation-list location parsing.

## Change

Parse both fields as doubles and reject the record unless conversion succeeds and the converted population (in inhabitants) and altitude fit in `int`. This keeps existing representable sentinel values and negative altitudes.

## Validation

Built `testLocationDistance` with Qt 6.11.2. The regression rejects NaN and out-of-range population and altitude values, and verifies that the `-9999` population sentinel and a negative altitude remain accepted. All 11 tests passed. `git diff --check` passed.
