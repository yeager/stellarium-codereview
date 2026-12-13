# Guard malformed MTL illumination values

**Severity: Low**

## Defect

When an MTL `illum` operand is non-numeric, `parseInt` returns false without writing its output. The parser nevertheless reads the uninitialized local value in range checks and enum assignments before rejecting the material file. This is undefined behavior on malformed input.

## Fix

Initialize the parsed value and perform range checks, conversions, and assignment only when parsing succeeds.

## Validation

A regression test confirms that a non-numeric `illum` value is rejected. The focused test passed under Valgrind with origin tracking, and the rebuilt `testStelOBJ` executable passed all 30 tests.
