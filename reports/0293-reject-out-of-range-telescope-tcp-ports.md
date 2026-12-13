# Reject out-of-range telescope TCP ports

**Severity: Medium**

Telescope TCP connection parameters accept any digit sequence as a port, then cast it directly to `quint16`. Values above 65535 wrap: for example, `65537` is treated as port 1. This can prevent a configured telescope from connecting or connect to a different local service than the user specified.

The constructor now rejects an empty host and validates the parsed port as 1–65535 before conversion. Invalid values leave the output port unchanged.

## Validation

- `testTelescopeConfigurationValidation`: 6 passed, 0 failed.
- Built `TelescopeControl-static`, `testTelescopeConfigurationValidation`, and `stellarium`.
