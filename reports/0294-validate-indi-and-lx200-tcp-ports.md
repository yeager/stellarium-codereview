# Validate INDI and LX200 TCP endpoints

**Severity: Low**

The INDI client attempted a connection with an empty host and port 0 when its parameter string did not match the expected format. For matching strings, it converted port values without checking the TCP range. LX200 likewise passed a parsed port to the network connector without validating that it was between 1 and 65535.

Both clients now reject malformed endpoints before starting a connection and reuse the validated port parser added for Telescope TCP clients.

## Validation

- `testTelescopeConfigurationValidation`: 7 passed, 0 failed.
- Built `TelescopeControl_INDI`, `TelescopeControl_Lx200`, `TelescopeControl-static`, `testTelescopeConfigurationValidation`, and `stellarium`.
