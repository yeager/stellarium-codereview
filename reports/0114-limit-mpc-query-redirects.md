# Limit MPC query redirects

## Finding

`receiveQueryReply()` follows 301, 302 and 307 responses by issuing another request, with no redirect limit or cycle check. A loop can cause repeated MPC requests until the query's 60-second timeout fires.

## Fix

Allow at most five redirects for a query. On the next redirect, stop the chain, remove the progress UI, display an error, and restore the query controls.

## Validation

- Added unit coverage for the redirect boundary (zero, maximum minus one, maximum and negative counts).
- Built `SolarSystemEditor-static` and `testSolarSystemEditor` with Qt 6.11.2 and GCC 15.3.0.
- `testSolarSystemEditor`: 13 passed, 0 failed.
- The test covers the limit function, not an end-to-end HTTP redirect loop in the dialog.
