# Report invalid AAVSO query selections

**Severity: Low**

`OnlineQueries::queryAAVSO()` showed a loading message before validating the selected object. With no selection, a non-star selection, or a non-HIP star, it returned without starting a request or replacing the message. It also indexed the second part of a loosely checked identifier without verifying its shape.

The method now validates selection and HIP-number parsing before showing the loading state. Invalid selections receive an explanatory message, and malformed or nonpositive HIP numbers are rejected.

## Validation

- Built the OnlineQueries static library with Qt 6.11.2.
- Built and ran `testAavsoSelection`: PASS, 4 QtTest cases covering selection states and HIP identifier parsing.
