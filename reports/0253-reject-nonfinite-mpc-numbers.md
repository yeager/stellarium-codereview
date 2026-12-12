# Reject non-finite MPC orbital values

**Severity: Medium**

## Finding

The MPC comet and minor-planet parsers treated successful `QString::toDouble()` conversion as sufficient validation. Qt reports successful conversion for `nan`, `inf`, and `-inf`; those values could be stored as orbital elements or magnitude parameters and then used in orbit calculations.

## Fix

Require every parsed MPC number to be finite as well as convertible. Invalid required orbital values reject the record. Invalid optional comet magnitude values remain omitted.

## Validation

- A Qt 6.11.2 reproduction confirms `toDouble(&ok)` returns `ok=true` for `nan`, `inf`, and `-inf`.
- `testMpcOrbitalNumbersMustBeFinite` accepts a finite exponent value, rejects non-finite and malformed values, and verifies the output is unchanged on failure.
- The `testSolarSystemEditor` and `stellarium` build targets complete successfully.
- See [before reproduction](../evidence/runtime-tests/before-mpc-nonfinite-numbers.txt) and [after validation](../evidence/runtime-tests/after-mpc-nonfinite-numbers.txt).
