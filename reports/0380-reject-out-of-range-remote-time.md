# Reject out-of-range RemoteControl time requests

**Severity: Low**

The `/main/time` endpoint accepted finite Julian Days outside Stellarium’s supported range. `StelCore::setJD()` silently ignored those values, but the endpoint still reported success.

Validate requests against the shared Julian Day range and return HTTP 400 when the value is outside it.

## Validation

- `testRemoteControl`: passed, including lower and upper range endpoints and a value above the maximum.
- `git diff --check`: passed.
