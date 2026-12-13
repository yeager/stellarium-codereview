# Validate LX200 position frames

**Severity: Medium**

The LX200 RA and declination handlers converted response bytes to numbers without checking that the bytes were decimal digits or that the fields were within their coordinate ranges. Invalid frames could therefore report out-of-range telescope coordinates as valid. The declination handler also continued parsing after a malformed degree marker, and accepted nonzero arcseconds at the celestial pole.

Parse the short and long response formats with digit, delimiter, and range checks before updating telescope state. Invalid complete frames return an error; incomplete frames remain pending.

## Validation

- `testLx200Response`: 4 test functions passed.
- `TelescopeControl_Lx200` built successfully.
- `git diff --check`: passed.
